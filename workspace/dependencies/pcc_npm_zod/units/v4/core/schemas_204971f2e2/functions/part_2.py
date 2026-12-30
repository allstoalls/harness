# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_def81c57f8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_def81c57f8(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, local_t2p_l1419_3bca362783_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_def81c57f8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_def81c57f8, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_def81c57f8:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_def81c57f8 = True
    with state._heap.frame(state, (local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, local_t2p_l1419_3bca362783_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l1415_7f79b0c548_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l1419_3bca362783_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1416_b1b9360b0e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1417_99a0287a9e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_0c5d2dde97(state, value_7, value_9, value_11, value_13)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb503af2d7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb503af2d7(state, local_t2p_l1671_6371ac42f6_0, local_t2p_l1672_81284dc594_1, local_t2p_l1673_422f307572_2, local_t2p_l1674_9f13339adc_3, local_t2p_l1675_fb8b5f4f14_4, local_t2p_l1676_cd24b91367_5, local_t2p_l1677_ab66f141b7_6, local_t2p_l1678_c6eacc41ab_7, local_t2p_l1679_46fe852cfd_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb503af2d7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb503af2d7, unit_05c5b9600a1d, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b2f09dbb9d56, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb503af2d7:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb503af2d7 = True
    with state._heap.frame(state, (local_t2p_l1671_6371ac42f6_0, local_t2p_l1672_81284dc594_1, local_t2p_l1673_422f307572_2, local_t2p_l1674_9f13339adc_3, local_t2p_l1675_fb8b5f4f14_4, local_t2p_l1676_cd24b91367_5, local_t2p_l1677_ab66f141b7_6, local_t2p_l1678_c6eacc41ab_7, local_t2p_l1679_46fe852cfd_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("result")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l1680_abe991f14e_12 = value_12
                _roots.scopes[-1].append(local_t2p_l1680_abe991f14e_12)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = local_t2p_l1679_46fe852cfd_8.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("skipChecks")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_20 = local_t2p_l1671_6371ac42f6_0.get()
                                _stmt_stack[-1].append(value_20)
                                if value_20 is None:
                                    raise PortableFault(1, None)
                                value_21 = value_20.get()
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell("_zod")
                                _stmt_stack[-1].append(value_23)
                                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                                _stmt_stack[-1].append(value_24)
                                local_t2p_l1681_d4ba3146b3_24 = value_24
                                _roots.scopes[-1].append(local_t2p_l1681_d4ba3146b3_24)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l1681_d4ba3146b3_24
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = "parse"
                                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_27, value_30)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l1682_9317f877b3_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l1682_9317f877b3_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l1681_d4ba3146b3_24
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = local_t2p_l1682_9317f877b3_31
                                value_36 = _Cell(value_35)
                                _stmt_stack[-1].append(value_36)
                                value_37 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_34, value_36)
                                _stmt_stack[-1].append(value_37)
                                local_t2p_l1683_417405a233_37 = value_37
                                _roots.scopes[-1].append(local_t2p_l1683_417405a233_37)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_39 = local_t2p_l1683_417405a233_37
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = local_t2p_l1681_d4ba3146b3_24
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = local_t2p_l1682_9317f877b3_31
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            with _roots.heap.scope_context:
                                try:
                                    value_45 = local_t2p_l1678_c6eacc41ab_7.get()
                                    value_46 = _Cell(value_45)
                                    value_47 = local_t2p_l1679_46fe852cfd_8.get()
                                    value_48 = _Cell(value_47)
                                    value_49 = _Vector([value_46, value_48], 2)
                                    local_t2p_l1684_164d789558_49 = _roots.bind(_Cell(value_49))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_51 = _roots.keep(local_t2p_l1684_164d789558_49)
                                value_52 = value_51
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_40, value_42, value_44, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = value_54
                        raise _Return(value_55)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l1679_46fe852cfd_8.get()
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell("direction")
                _stmt_stack[-1].append(value_58)
                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = "backward"
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_60, value_63)
                value_65 = value_64
                value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_67)
                if value_68:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_69 = _Cell("canary")
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(False)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_69, value_70)
                            _stmt_stack[-1].append(value_71)
                            local_t2p_l1685_791d5f4095_71 = value_71
                            _roots.scopes[-1].append(local_t2p_l1685_791d5f4095_71)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_73 = local_t2p_l1685_791d5f4095_71
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_75 = local_t2p_l1671_6371ac42f6_0.get()
                                    _stmt_stack[-1].append(value_75)
                                    if value_75 is None:
                                        raise PortableFault(1, None)
                                    value_76 = value_75.get()
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                                    _stmt_stack[-1].append(value_79)
                                    local_t2p_l1686_fc54688f4c_79 = value_79
                                    _roots.scopes[-1].append(local_t2p_l1686_fc54688f4c_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l1686_fc54688f4c_79
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = "parse"
                                    value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_83,))
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_82, value_85)
                                    _stmt_stack[-1].append(value_86)
                                    local_t2p_l1687_333aa36c35_86 = value_86
                                    _roots.scopes[-1].append(local_t2p_l1687_333aa36c35_86)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_88 = local_t2p_l1686_fc54688f4c_79
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = local_t2p_l1687_333aa36c35_86
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_89, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    local_t2p_l1688_0a5879c86c_92 = value_92
                                    _roots.scopes[-1].append(local_t2p_l1688_0a5879c86c_92)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_94 = local_t2p_l1688_0a5879c86c_92
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = local_t2p_l1686_fc54688f4c_79
                                value_97 = _Cell(value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = local_t2p_l1687_333aa36c35_86
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        def value_100():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_101 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_101)
                                                    local_t2p_l1689_c3f853fbdd_101 = value_101
                                                    _roots.scopes[-1].append(local_t2p_l1689_c3f853fbdd_101)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_103 = local_t2p_l1689_c3f853fbdd_101
                                                    value_104 = _Cell(value_103)
                                                    _stmt_stack[-1].append(value_104)
                                                    value_105 = _Cell("value")
                                                    _stmt_stack[-1].append(value_105)
                                                    value_106 = local_t2p_l1678_c6eacc41ab_7.get()
                                                    _stmt_stack[-1].append(value_106)
                                                    value_107 = _Cell(value_106)
                                                    _stmt_stack[-1].append(value_107)
                                                    value_108 = _Cell("value")
                                                    _stmt_stack[-1].append(value_108)
                                                    value_109 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_107, value_108)
                                                    _stmt_stack[-1].append(value_109)
                                                    value_110 = _Cell(value_109)
                                                    _stmt_stack[-1].append(value_110)
                                                    value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_104, value_105, value_110)
                                                except (_Return, _Thrown) as _stmt_error:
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
                                                    value_112 = local_t2p_l1689_c3f853fbdd_101
                                                    value_113 = _Cell(value_112)
                                                    _stmt_stack[-1].append(value_113)
                                                    value_114 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_114)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_115 = _Vector([], 0)
                                                            local_t2p_l1690_235914cbbd_115 = _roots.bind(_Cell(value_115))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_117 = _roots.keep(local_t2p_l1690_235914cbbd_115)
                                                        value_118 = value_117
                                                    value_119 = _Cell(value_118)
                                                    _stmt_stack[-1].append(value_119)
                                                    value_120 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_119)
                                                    _stmt_stack[-1].append(value_120)
                                                    value_121 = _Cell(value_120)
                                                    _stmt_stack[-1].append(value_121)
                                                    value_122 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_113, value_114, value_121)
                                                value_123 = local_t2p_l1689_c3f853fbdd_101
                                                value_124 = value_123
                                            return value_124
                                        value_125 = _roots.keep(value_100())
                                        value_126 = _Cell(value_125)
                                        _stmt_stack[-1].append(value_126)
                                        def value_127():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_128 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                    _stmt_stack[-1].append(value_128)
                                                    local_t2p_l1691_5103abea50_128 = value_128
                                                    _roots.scopes[-1].append(local_t2p_l1691_5103abea50_128)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_130 = local_t2p_l1691_5103abea50_128
                                                    value_131 = _Cell(value_130)
                                                    _stmt_stack[-1].append(value_131)
                                                    value_132 = local_t2p_l1679_46fe852cfd_8.get()
                                                    _stmt_stack[-1].append(value_132)
                                                    value_133 = _Cell(value_132)
                                                    _stmt_stack[-1].append(value_133)
                                                    value_134 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_131, value_133)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_135 = local_t2p_l1691_5103abea50_128
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = _Cell("skipChecks")
                                                    _stmt_stack[-1].append(value_137)
                                                    value_138 = True
                                                    value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_138,))
                                                    _stmt_stack[-1].append(value_139)
                                                    value_140 = _Cell(value_139)
                                                    _stmt_stack[-1].append(value_140)
                                                    value_141 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_136, value_137, value_140)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_142 = local_t2p_l1691_5103abea50_128
                                                value_143 = value_142
                                            return value_143
                                        value_144 = _roots.keep(value_127())
                                        value_145 = _Cell(value_144)
                                        _stmt_stack[-1].append(value_145)
                                        value_146 = _roots.keep(_Vector([value_126, value_145], 2))
                                        local_t2p_l1692_eda90cdc6e_146 = _roots.bind(_Cell(value_146))
                                    value_148 = _roots.keep(local_t2p_l1692_eda90cdc6e_146)
                                    value_149 = value_148
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_95, value_97, value_99, value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = value_151
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_74, value_153)
                        with _roots.heap.statement_context:
                            value_155 = local_t2p_l1685_791d5f4095_71
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = _Cell("Promise")
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(True)
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_159, value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_158, value_162)
                            value_164 = value_163
                            value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_164,))
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_166)
                            if value_167:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_168 = local_t2p_l1685_791d5f4095_71
                                            value_169 = _Cell(value_168)
                                            _stmt_stack[-1].append(value_169)
                                            value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                                            _stmt_stack[-1].append(value_170)
                                            local_t2p_l1693_155f42afa1_170 = value_170
                                            _roots.scopes[-1].append(local_t2p_l1693_155f42afa1_170)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_172 = local_t2p_l1693_155f42afa1_170
                                            value_173 = _Cell(value_172)
                                            _stmt_stack[-1].append(value_173)
                                            value_174 = "then"
                                            value_175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_174,))
                                            _stmt_stack[-1].append(value_175)
                                            value_176 = _Cell(value_175)
                                            _stmt_stack[-1].append(value_176)
                                            value_177 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_173, value_176)
                                            _stmt_stack[-1].append(value_177)
                                            local_t2p_l1694_652d4f0a7a_177 = value_177
                                            _roots.scopes[-1].append(local_t2p_l1694_652d4f0a7a_177)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_179 = local_t2p_l1693_155f42afa1_170
                                            value_180 = _Cell(value_179)
                                            _stmt_stack[-1].append(value_180)
                                            value_181 = local_t2p_l1694_652d4f0a7a_177
                                            value_182 = _Cell(value_181)
                                            _stmt_stack[-1].append(value_182)
                                            value_183 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_180, value_182)
                                            _stmt_stack[-1].append(value_183)
                                            local_t2p_l1695_0aae7a2891_183 = value_183
                                            _roots.scopes[-1].append(local_t2p_l1695_0aae7a2891_183)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_185 = local_t2p_l1695_0aae7a2891_183
                                        value_186 = _Cell(value_185)
                                        _stmt_stack[-1].append(value_186)
                                        value_187 = local_t2p_l1693_155f42afa1_170
                                        value_188 = _Cell(value_187)
                                        _stmt_stack[-1].append(value_188)
                                        value_189 = local_t2p_l1694_652d4f0a7a_177
                                        value_190 = _Cell(value_189)
                                        _stmt_stack[-1].append(value_190)
                                        def value_191():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_192 = _Cell("")
                                                    _stmt_stack[-1].append(value_192)
                                                    value_193 = _Cell(1.0)
                                                    _stmt_stack[-1].append(value_193)
                                                    value_194 = _Cell("(canary) => {\n                        return handleCanaryResult(canary, payload, ctx);\n                    }")
                                                    _stmt_stack[-1].append(value_194)
                                                    value_195 = _Cell(False)
                                                    _stmt_stack[-1].append(value_195)
                                                    value_196 = _Cell(True)
                                                    _stmt_stack[-1].append(value_196)
                                                    value_197 = local_t2p_l1674_9f13339adc_3.get()
                                                    _stmt_stack[-1].append(value_197)
                                                    value_198 = _Cell(value_197)
                                                    _stmt_stack[-1].append(value_198)
                                                    value_199 = local_t2p_l1678_c6eacc41ab_7.get()
                                                    _stmt_stack[-1].append(value_199)
                                                    value_200 = _Cell(value_199)
                                                    _stmt_stack[-1].append(value_200)
                                                    value_201 = local_t2p_l1679_46fe852cfd_8.get()
                                                    _stmt_stack[-1].append(value_201)
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    def value_203(capture0, capture1, capture2):
                                                        def invoke(argument3, argument4, argument5, argument6):
                                                            return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_232f584d78(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                                        def clone():
                                                            value_204 = capture0.get()
                                                            value_205 = _Cell(value_204)
                                                            value_206 = capture1.get()
                                                            value_207 = _storage._copy_e18b50ad06c684(value_206, True)
                                                            value_208 = _Cell(value_207)
                                                            value_209 = capture2.get()
                                                            value_210 = _storage._copy_e18b50ad06c684(value_209, True)
                                                            value_211 = _Cell(value_210)
                                                            return value_203(value_205, value_208, value_211)
                                                        return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_232f584d78, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_232f584d78), (state, capture0, capture1, capture2,))
                                                    value_212 = _roots.keep(value_203(value_198, value_200, value_202))
                                                    value_213 = _Cell(value_212)
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_192, value_193, value_194, value_195, value_196, value_213)
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = _Cell(value_214)
                                                    _stmt_stack[-1].append(value_215)
                                                    value_216 = _roots.keep(_Vector([value_215], 1))
                                                    local_t2p_l1696_7c082f9cd6_216 = _roots.bind(_Cell(value_216))
                                                value_218 = _roots.keep(local_t2p_l1696_7c082f9cd6_216)
                                                value_219 = value_218
                                            return value_219
                                        value_220 = _roots.keep(value_191())
                                        value_221 = _Cell(value_220)
                                        _stmt_stack[-1].append(value_221)
                                        value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_186, value_188, value_190, value_221)
                                        _stmt_stack[-1].append(value_222)
                                        value_223 = value_222
                                    raise _Return(value_223)
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_224 = local_t2p_l1674_9f13339adc_3.get()
                            _stmt_stack[-1].append(value_224)
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_230 = local_t2p_l1685_791d5f4095_71
                                    value_231 = _Cell(value_230)
                                    _stmt_stack[-1].append(value_231)
                                    value_232 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_231)
                                    _stmt_stack[-1].append(value_232)
                                    value_233 = _Cell(value_232)
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = local_t2p_l1678_c6eacc41ab_7.get()
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = local_t2p_l1679_46fe852cfd_8.get()
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _roots.keep(_Vector([value_233, value_235, value_237], 3))
                                    local_t2p_l1697_c311290fba_238 = _roots.bind(_Cell(value_238))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_240 = _roots.keep(local_t2p_l1697_c311290fba_238)
                                value_241 = value_240
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = _Cell("handleCanaryResult")
                            _stmt_stack[-1].append(value_243)
                            value_244 = _Cell(True)
                            _stmt_stack[-1].append(value_244)
                            value_245 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_227, value_229, value_242, value_243, value_244)
                            _stmt_stack[-1].append(value_245)
                            raise _Return(value_245)
                        except (_Return, _Thrown) as _stmt_error:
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
                value_246 = local_t2p_l1680_abe991f14e_12
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_248 = local_t2p_l1671_6371ac42f6_0.get()
                        _stmt_stack[-1].append(value_248)
                        if value_248 is None:
                            raise PortableFault(1, None)
                        value_249 = value_248.get()
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell("_zod")
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_250, value_251)
                        _stmt_stack[-1].append(value_252)
                        local_t2p_l1698_874b103f2b_252 = value_252
                        _roots.scopes[-1].append(local_t2p_l1698_874b103f2b_252)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_254 = local_t2p_l1698_874b103f2b_252
                        value_255 = _Cell(value_254)
                        _stmt_stack[-1].append(value_255)
                        value_256 = "parse"
                        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_255, value_258)
                        _stmt_stack[-1].append(value_259)
                        local_t2p_l1699_9ba02651eb_259 = value_259
                        _roots.scopes[-1].append(local_t2p_l1699_9ba02651eb_259)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_261 = local_t2p_l1698_874b103f2b_252
                        value_262 = _Cell(value_261)
                        _stmt_stack[-1].append(value_262)
                        value_263 = local_t2p_l1699_9ba02651eb_259
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_262, value_264)
                        _stmt_stack[-1].append(value_265)
                        local_t2p_l1700_2c73da1af7_265 = value_265
                        _roots.scopes[-1].append(local_t2p_l1700_2c73da1af7_265)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_267 = local_t2p_l1700_2c73da1af7_265
                    value_268 = _Cell(value_267)
                    _stmt_stack[-1].append(value_268)
                    value_269 = local_t2p_l1698_874b103f2b_252
                    value_270 = _Cell(value_269)
                    _stmt_stack[-1].append(value_270)
                    value_271 = local_t2p_l1699_9ba02651eb_259
                    value_272 = _Cell(value_271)
                    _stmt_stack[-1].append(value_272)
                    with _roots.heap.scope_context:
                        try:
                            value_273 = local_t2p_l1678_c6eacc41ab_7.get()
                            value_274 = _Cell(value_273)
                            value_275 = local_t2p_l1679_46fe852cfd_8.get()
                            value_276 = _Cell(value_275)
                            value_277 = _Vector([value_274, value_276], 2)
                            local_t2p_l1701_d334225e2d_277 = _roots.bind(_Cell(value_277))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_279 = _roots.keep(local_t2p_l1701_d334225e2d_277)
                        value_280 = value_279
                    value_281 = _Cell(value_280)
                    _stmt_stack[-1].append(value_281)
                    value_282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_268, value_270, value_272, value_281)
                    _stmt_stack[-1].append(value_282)
                    value_283 = value_282
                value_284 = _Cell(value_283)
                _stmt_stack[-1].append(value_284)
                value_285 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_247, value_284)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_286 = local_t2p_l1680_abe991f14e_12
                value_287 = _Cell(value_286)
                _stmt_stack[-1].append(value_287)
                value_288 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_287)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(value_288)
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell("Promise")
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(True)
                _stmt_stack[-1].append(value_291)
                value_292 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_290, value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_289, value_293)
                value_295 = value_294
                value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_295,))
                _stmt_stack[-1].append(value_296)
                value_297 = _Cell(value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_297)
                if value_298:
                    _stmt_stack.append([])
                    try:
                        value_299 = local_t2p_l1679_46fe852cfd_8.get()
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell("async")
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_300, value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = False
                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_304,))
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_303, value_306)
                        value_308 = value_307
                        value_309 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_308,))
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_310)
                        if value_311:
                            _stmt_stack.append([])
                            try:
                                value_312 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                                _stmt_stack[-1].append(value_312)
                                value_313 = _Cell(value_312)
                                _stmt_stack[-1].append(value_313)
                                value_314 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_313)
                                _stmt_stack[-1].append(value_314)
                                value_315 = _Cell(value_314)
                                _stmt_stack[-1].append(value_315)
                                value_316 = _Cell("$ZodAsyncError")
                                _stmt_stack[-1].append(value_316)
                                value_317 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_315, value_316)
                                _stmt_stack[-1].append(value_317)
                                value_318 = _Cell(value_317)
                                _stmt_stack[-1].append(value_318)
                                with _roots.heap.scope_context:
                                    try:
                                        value_319 = _Vector([], 0)
                                        local_t2p_l1702_81478edeba_319 = _roots.bind(_Cell(value_319))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_321 = _roots.keep(local_t2p_l1702_81478edeba_319)
                                    value_322 = value_321
                                value_323 = _Cell(value_322)
                                _stmt_stack[-1].append(value_323)
                                value_324 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_318, value_323)
                                _stmt_stack[-1].append(value_324)
                                raise _Thrown("_exception_e18b50ad06c684", value_324, True)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_325 = local_t2p_l1680_abe991f14e_12
                                value_326 = _Cell(value_325)
                                _stmt_stack[-1].append(value_326)
                                value_327 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_326)
                                _stmt_stack[-1].append(value_327)
                                local_t2p_l1703_c1481a5fc4_327 = value_327
                                _roots.scopes[-1].append(local_t2p_l1703_c1481a5fc4_327)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_329 = local_t2p_l1703_c1481a5fc4_327
                                value_330 = _Cell(value_329)
                                _stmt_stack[-1].append(value_330)
                                value_331 = "then"
                                value_332 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_331,))
                                _stmt_stack[-1].append(value_332)
                                value_333 = _Cell(value_332)
                                _stmt_stack[-1].append(value_333)
                                value_334 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_330, value_333)
                                _stmt_stack[-1].append(value_334)
                                local_t2p_l1704_1b585e45bc_334 = value_334
                                _roots.scopes[-1].append(local_t2p_l1704_1b585e45bc_334)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_336 = local_t2p_l1703_c1481a5fc4_327
                                value_337 = _Cell(value_336)
                                _stmt_stack[-1].append(value_337)
                                value_338 = local_t2p_l1704_1b585e45bc_334
                                value_339 = _Cell(value_338)
                                _stmt_stack[-1].append(value_339)
                                value_340 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_337, value_339)
                                _stmt_stack[-1].append(value_340)
                                local_t2p_l1705_ce9486d568_340 = value_340
                                _roots.scopes[-1].append(local_t2p_l1705_ce9486d568_340)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_342 = local_t2p_l1705_ce9486d568_340
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = local_t2p_l1703_c1481a5fc4_327
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = local_t2p_l1704_1b585e45bc_334
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_348 = _Cell("")
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = _Cell("(result) => runChecks(result, checks, ctx)")
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = _Cell(False)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = _Cell(True)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = local_t2p_l1672_81284dc594_1.get()
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = _Cell(value_353)
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = local_t2p_l1673_422f307572_2.get()
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = _Cell(value_355)
                                    _stmt_stack[-1].append(value_356)
                                    value_357 = local_t2p_l1679_46fe852cfd_8.get()
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = _Cell(value_357)
                                    _stmt_stack[-1].append(value_358)
                                    def value_359(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_360 = capture0.get()
                                            value_361 = _Cell(value_360)
                                            value_362 = capture1.get()
                                            value_363 = _Cell(value_362)
                                            value_364 = capture2.get()
                                            value_365 = _storage._copy_e18b50ad06c684(value_364, True)
                                            value_366 = _Cell(value_365)
                                            return value_359(value_361, value_363, value_366)
                                        return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_1931c59d57), (state, capture0, capture1, capture2,))
                                    value_367 = _roots.keep(value_359(value_354, value_356, value_358))
                                    value_368 = _Cell(value_367)
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_348, value_349, value_350, value_351, value_352, value_368)
                                    _stmt_stack[-1].append(value_369)
                                    value_370 = _Cell(value_369)
                                    _stmt_stack[-1].append(value_370)
                                    value_371 = _roots.keep(_Vector([value_370], 1))
                                    local_t2p_l1706_072e590982_371 = _roots.bind(_Cell(value_371))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_373 = _roots.keep(local_t2p_l1706_072e590982_371)
                                value_374 = value_373
                            value_375 = _Cell(value_374)
                            _stmt_stack[-1].append(value_375)
                            value_376 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_343, value_345, value_347, value_375)
                            _stmt_stack[-1].append(value_376)
                            value_377 = value_376
                        raise _Return(value_377)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_378 = local_t2p_l1673_422f307572_2.get()
                _stmt_stack[-1].append(value_378)
                value_379 = _Cell(value_378)
                _stmt_stack[-1].append(value_379)
                value_380 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_379)
                _stmt_stack[-1].append(value_380)
                value_381 = _Cell(value_380)
                _stmt_stack[-1].append(value_381)
                value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_382)
                value_383 = _Cell(value_382)
                _stmt_stack[-1].append(value_383)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_384 = local_t2p_l1680_abe991f14e_12
                        value_385 = _Cell(value_384)
                        _stmt_stack[-1].append(value_385)
                        value_386 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = local_t2p_l1672_81284dc594_1.get()
                        _stmt_stack[-1].append(value_388)
                        value_389 = _Cell(value_388)
                        _stmt_stack[-1].append(value_389)
                        value_390 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = local_t2p_l1679_46fe852cfd_8.get()
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = _roots.keep(_Vector([value_387, value_391, value_393], 3))
                        local_t2p_l1707_3c87365ab9_394 = _roots.bind(_Cell(value_394))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_396 = _roots.keep(local_t2p_l1707_3c87365ab9_394)
                    value_397 = value_396
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                value_399 = _Cell("runChecks")
                _stmt_stack[-1].append(value_399)
                value_400 = _Cell(True)
                _stmt_stack[-1].append(value_400)
                value_401 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_381, value_383, value_398, value_399, value_400)
                _stmt_stack[-1].append(value_401)
                raise _Return(value_401)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_402)
                raise _Return(value_402)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_62050035ea = False
def fn____npm_cache_packages_e149b34141797f1bdf_62050035ea(state, local_t2p_l1845_fb27d92f6e_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_62050035ea"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_62050035ea, unit_232313f05355, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_62050035ea:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_62050035ea = True
    with state._heap.frame(state, (local_t2p_l1845_fb27d92f6e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1845_fb27d92f6e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("@t2:async:5667:5723:result")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1845_fb27d92f6e_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("@t2:async:5651:5667:head")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l1845_fb27d92f6e_0.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("@t2:async:5667:5723:arguments")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArguments_7973____2cfd68f65b(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("toStandardResult")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(True)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_9, value_11, value_16, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncTemp_7517____62f75387a0(state, value_3, value_4, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = local_t2p_l1845_fb27d92f6e_0.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                def value_24():
                    def invoke(argument0):
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_167636f827(state, _Cell(argument0))
                    def clone():
                        return value_24()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_167636f827, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_167636f827), (state, ))
                value_25 = _roots.keep(value_24())
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_23, value_26)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ba54e62271 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ba54e62271(state, local_t2p_l1848_9e43fe2c72_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ba54e62271"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba54e62271, unit_a28d0c353178, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba54e62271:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ba54e62271 = True
    with state._heap.frame(state, (local_t2p_l1848_9e43fe2c72_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1848_9e43fe2c72_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("@t2:async:5667:5723:arguments")
                _stmt_stack[-1].append(value_4)
                value_5 = local_t2p_l1848_9e43fe2c72_0.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncArgument_8269____5a30abf791(state, value_3, value_4, value_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l1848_9e43fe2c72_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke(argument0):
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ed552e29a6(state, _Cell(argument0))
                    def clone():
                        return value_12()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ed552e29a6, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ed552e29a6), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_11, value_14)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7cc2ff5162 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7cc2ff5162(state, local_t2p_l1945_c177fcdab3_0, local_t2p_l1946_3867da3718_1, local_t2p_l1947_7d23d56ec0_2, local_t2p_l1948_3a6e1f72a0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7cc2ff5162"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cc2ff5162, unit_31bab27ef392, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cc2ff5162:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7cc2ff5162 = True
    with state._heap.frame(state, (local_t2p_l1945_c177fcdab3_0, local_t2p_l1946_3867da3718_1, local_t2p_l1947_7d23d56ec0_2, local_t2p_l1948_3a6e1f72a0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1948_3a6e1f72a0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1945_c177fcdab3_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1946_3867da3718_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1948_3a6e1f72a0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1948_3a6e1f72a0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_549b6ddbf1(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c05db7812c = False
def fn____npm_cache_packages_e149b34141797f1bdf_c05db7812c(state, local_t2p_l1962_a090753d35_0, local_t2p_l1963_76f0b6ca26_1, local_t2p_l1964_7d83f17a53_2, local_t2p_l1965_cec1d26e1f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c05db7812c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c05db7812c, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c05db7812c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c05db7812c = True
    with state._heap.frame(state, (local_t2p_l1962_a090753d35_0, local_t2p_l1963_76f0b6ca26_1, local_t2p_l1964_7d83f17a53_2, local_t2p_l1965_cec1d26e1f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1965_cec1d26e1f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1962_a090753d35_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1963_76f0b6ca26_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1965_cec1d26e1f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1965_cec1d26e1f_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_b96fc0c08b(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7671168c = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f7671168c(state, local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1, local_t2p_l1997_acde40acd6_2, local_t2p_l1998_b44d98d499_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f7671168c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7671168c, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7671168c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f7671168c = True
    with state._heap.frame(state, (local_t2p_l1995_68253e7ea1_0, local_t2p_l1996_356c446084_1, local_t2p_l1997_acde40acd6_2, local_t2p_l1998_b44d98d499_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l1998_b44d98d499_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l1995_68253e7ea1_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l1996_356c446084_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l1998_b44d98d499_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l1998_b44d98d499_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_ad80a40532(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4(state, local_t2p_l2134_d72e05915b_0, local_t2p_l2135_a8c0a85d66_1, local_t2p_l2136_a5b7911545_2, local_t2p_l2137_bb41b57ae8_3, local_t2p_l2138_70ba8f31e4_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4, unit_0fd696333616, unit_232313f05355, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc14522cb4 = True
    with state._heap.frame(state, (local_t2p_l2134_d72e05915b_0, local_t2p_l2135_a8c0a85d66_1, local_t2p_l2136_a5b7911545_2, local_t2p_l2137_bb41b57ae8_3, local_t2p_l2138_70ba8f31e4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2138_70ba8f31e4_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("length")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell("undefined")
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(True)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_14)
                        value_16 = not (value_15)
                        value_17 = value_16
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l2139_af7692fc3a_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l2139_af7692fc3a_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l2139_af7692fc3a_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_21)
                    if value_22:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_24 = _Cell("Number")
                                        _stmt_stack[-1].append(value_24)
                                        value_25 = _Cell(True)
                                        _stmt_stack[-1].append(value_25)
                                        value_26 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_24, value_25)
                                        _stmt_stack[-1].append(value_26)
                                        local_t2p_l2140_a332380b36_26 = value_26
                                        _roots.scopes[-1].append(local_t2p_l2140_a332380b36_26)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_28 = local_t2p_l2140_a332380b36_26
                                        value_29 = _Cell(value_28)
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = "isInteger"
                                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _Cell(value_31)
                                        _stmt_stack[-1].append(value_32)
                                        value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                        _stmt_stack[-1].append(value_33)
                                        local_t2p_l2141_f343ed8047_33 = value_33
                                        _roots.scopes[-1].append(local_t2p_l2141_f343ed8047_33)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_35 = local_t2p_l2140_a332380b36_26
                                        value_36 = _Cell(value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = local_t2p_l2141_f343ed8047_33
                                        value_38 = _Cell(value_37)
                                        _stmt_stack[-1].append(value_38)
                                        value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                        _stmt_stack[-1].append(value_39)
                                        local_t2p_l2142_9ddc4df635_39 = value_39
                                        _roots.scopes[-1].append(local_t2p_l2142_9ddc4df635_39)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_41 = local_t2p_l2142_9ddc4df635_39
                                    value_42 = _Cell(value_41)
                                    _stmt_stack[-1].append(value_42)
                                    value_43 = local_t2p_l2140_a332380b36_26
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = local_t2p_l2141_f343ed8047_33
                                    value_46 = _Cell(value_45)
                                    _stmt_stack[-1].append(value_46)
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_47 = local_t2p_l2138_70ba8f31e4_4.get()
                                            _stmt_stack[-1].append(value_47)
                                            value_48 = _Cell(value_47)
                                            _stmt_stack[-1].append(value_48)
                                            value_49 = _Cell("length")
                                            _stmt_stack[-1].append(value_49)
                                            value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = _Cell(value_50)
                                            _stmt_stack[-1].append(value_51)
                                            value_52 = _roots.keep(_Vector([value_51], 1))
                                            local_t2p_l2143_af3c324277_52 = _roots.bind(_Cell(value_52))
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_54 = _roots.keep(local_t2p_l2143_af3c324277_52)
                                        value_55 = value_54
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_56)
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = value_57
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_59)
                                value_61 = not (value_60)
                                value_62 = value_61
                                value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_62,))
                                _stmt_stack[-1].append(value_63)
                                local_t2p_l2144_a848b50348_63 = value_63
                                _roots.scopes[-1].append(local_t2p_l2144_a848b50348_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = local_t2p_l2144_a848b50348_63
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_66)
                            if value_67:
                                value_69 = local_t2p_l2144_a848b50348_63
                                value_68 = value_69
                            else:
                                value_70 = local_t2p_l2138_70ba8f31e4_4.get()
                                _stmt_stack[-1].append(value_70)
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell("length")
                                _stmt_stack[-1].append(value_72)
                                value_73 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_71, value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = 1.0
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = _Cell("Lt")
                                _stmt_stack[-1].append(value_78)
                                value_79 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_74, value_77, value_78)
                                value_80 = value_79
                                value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_80,))
                                _stmt_stack[-1].append(value_81)
                                value_68 = value_81
                            value_82 = _roots.keep(value_68)
                        value_23 = value_82
                    else:
                        value_83 = local_t2p_l2139_af7692fc3a_18
                        value_23 = value_83
                    value_84 = _roots.keep(value_23)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                if value_86:
                    _stmt_stack.append([])
                    try:
                        value_87 = _Cell("Error")
                        _stmt_stack[-1].append(value_87)
                        value_88 = _Cell(True)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_87, value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_91 = "Invalid nanoid length: "
                                value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                                _stmt_stack[-1].append(value_92)
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l2138_70ba8f31e4_4.get()
                                _stmt_stack[-1].append(value_94)
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell("length")
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                                _stmt_stack[-1].append(value_97)
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = ""
                                value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_100, value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_93, value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = _Cell(value_106)
                                _stmt_stack[-1].append(value_107)
                                value_108 = _roots.keep(_Vector([value_107], 1))
                                local_t2p_l2145_586903718d_108 = _roots.bind(_Cell(value_108))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_110 = _roots.keep(local_t2p_l2145_586903718d_108)
                            value_111 = value_110
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_90, value_112)
                        _stmt_stack[-1].append(value_113)
                        raise _Thrown("_exception_e18b50ad06c684", value_113, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_114 = local_t2p_l2138_70ba8f31e4_4.get()
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell("pattern")
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_115, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l2146_336636d9f4_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l2146_336636d9f4_117)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_119 = local_t2p_l2146_336636d9f4_117
                    value_120 = value_119.tag
                    value_121 = value_120 == 0
                    value_122 = value_121
                    if not value_121:
                        value_123 = local_t2p_l2146_336636d9f4_117
                        value_124 = value_123.tag
                        value_125 = value_124 == 1
                        value_122 = value_125
                    if value_122:
                        with _roots.heap.scope_context:
                            try:
                                value_127 = local_t2p_l2138_70ba8f31e4_4.get()
                                local_t2p_l2147_f4b405b5bc_127 = value_127
                                _roots.scopes[-1].append(local_t2p_l2147_f4b405b5bc_127)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_129 = "pattern"
                                value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                                local_t2p_l2148_b0c31e9121_130 = value_130
                                _roots.scopes[-1].append(local_t2p_l2148_b0c31e9121_130)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    value_132 = local_t2p_l2138_70ba8f31e4_4.get()
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("length")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_133, value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = _Cell("undefined")
                                    _stmt_stack[-1].append(value_137)
                                    value_138 = _Cell(True)
                                    _stmt_stack[-1].append(value_138)
                                    value_139 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_137, value_138)
                                    _stmt_stack[-1].append(value_139)
                                    value_140 = _Cell(value_139)
                                    _stmt_stack[-1].append(value_140)
                                    value_141 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_136, value_140)
                                    value_142 = value_141
                                    value_143 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_142,))
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _Cell(value_143)
                                    _stmt_stack[-1].append(value_144)
                                    value_145 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_144)
                                    if value_145:
                                        value_147 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                        _stmt_stack[-1].append(value_147)
                                        value_148 = _Cell(value_147)
                                        _stmt_stack[-1].append(value_148)
                                        value_149 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_148)
                                        _stmt_stack[-1].append(value_149)
                                        value_150 = _Cell(value_149)
                                        _stmt_stack[-1].append(value_150)
                                        value_151 = _Cell("nanoid")
                                        _stmt_stack[-1].append(value_151)
                                        value_152 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_150, value_151)
                                        _stmt_stack[-1].append(value_152)
                                        value_146 = value_152
                                    else:
                                        def value_153():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_154 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                                    _stmt_stack[-1].append(value_154)
                                                    value_155 = _Cell(value_154)
                                                    _stmt_stack[-1].append(value_155)
                                                    value_156 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_155)
                                                    _stmt_stack[-1].append(value_156)
                                                    local_t2p_l2149_7e8e6a5ec7_156 = value_156
                                                    _roots.scopes[-1].append(local_t2p_l2149_7e8e6a5ec7_156)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_158 = local_t2p_l2149_7e8e6a5ec7_156
                                                    value_159 = _Cell(value_158)
                                                    _stmt_stack[-1].append(value_159)
                                                    value_160 = "nanoidOfLength"
                                                    value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                                                    _stmt_stack[-1].append(value_161)
                                                    value_162 = _Cell(value_161)
                                                    _stmt_stack[-1].append(value_162)
                                                    value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_159, value_162)
                                                    _stmt_stack[-1].append(value_163)
                                                    local_t2p_l2150_67249b4711_163 = value_163
                                                    _roots.scopes[-1].append(local_t2p_l2150_67249b4711_163)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_165 = local_t2p_l2149_7e8e6a5ec7_156
                                                    value_166 = _Cell(value_165)
                                                    _stmt_stack[-1].append(value_166)
                                                    value_167 = local_t2p_l2150_67249b4711_163
                                                    value_168 = _Cell(value_167)
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_166, value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    local_t2p_l2151_c22b369a8e_169 = value_169
                                                    _roots.scopes[-1].append(local_t2p_l2151_c22b369a8e_169)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_171 = local_t2p_l2151_c22b369a8e_169
                                                value_172 = _Cell(value_171)
                                                _stmt_stack[-1].append(value_172)
                                                value_173 = local_t2p_l2149_7e8e6a5ec7_156
                                                value_174 = _Cell(value_173)
                                                _stmt_stack[-1].append(value_174)
                                                value_175 = local_t2p_l2150_67249b4711_163
                                                value_176 = _Cell(value_175)
                                                _stmt_stack[-1].append(value_176)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_177 = local_t2p_l2138_70ba8f31e4_4.get()
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = _Cell(value_177)
                                                        _stmt_stack[-1].append(value_178)
                                                        value_179 = _Cell("length")
                                                        _stmt_stack[-1].append(value_179)
                                                        value_180 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_178, value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = _Cell(value_180)
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _roots.keep(_Vector([value_181], 1))
                                                        local_t2p_l2152_c7ee8a98fe_182 = _roots.bind(_Cell(value_182))
                                                    value_184 = _roots.keep(local_t2p_l2152_c7ee8a98fe_182)
                                                    value_185 = value_184
                                                value_186 = _Cell(value_185)
                                                _stmt_stack[-1].append(value_186)
                                                value_187 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_172, value_174, value_176, value_186)
                                                _stmt_stack[-1].append(value_187)
                                                value_188 = value_187
                                            return value_188
                                        value_189 = _roots.keep(value_153())
                                        value_146 = value_189
                                    local_t2p_l2153_4c8d611b52_189 = value_146
                                    _roots.scopes[-1].append(local_t2p_l2153_4c8d611b52_189)
                                _stmt_stack.append([])
                                try:
                                    value_191 = local_t2p_l2147_f4b405b5bc_127
                                    value_192 = _Cell(value_191)
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = local_t2p_l2148_b0c31e9121_130
                                    value_194 = _Cell(value_193)
                                    _stmt_stack[-1].append(value_194)
                                    value_195 = local_t2p_l2153_4c8d611b52_189
                                    value_196 = _Cell(value_195)
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell(True)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_192, value_194, value_196, value_197)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_199 = local_t2p_l2153_4c8d611b52_189
                                value_200 = value_199
                            value_201 = _roots.keep(value_200)
                        value_126 = value_201
                    else:
                        value_202 = local_t2p_l2146_336636d9f4_117
                        value_126 = value_202
                    value_203 = _roots.keep(value_126)
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_204 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_205, value_206)
                        _stmt_stack[-1].append(value_207)
                        local_t2p_l2154_e34bf3a406_207 = value_207
                        _roots.scopes[-1].append(local_t2p_l2154_e34bf3a406_207)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_209 = local_t2p_l2154_e34bf3a406_207
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = "init"
                        value_212 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_211,))
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell(value_212)
                        _stmt_stack[-1].append(value_213)
                        value_214 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_210, value_213)
                        _stmt_stack[-1].append(value_214)
                        local_t2p_l2155_4d58ccb075_214 = value_214
                        _roots.scopes[-1].append(local_t2p_l2155_4d58ccb075_214)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_216 = local_t2p_l2154_e34bf3a406_207
                        value_217 = _Cell(value_216)
                        _stmt_stack[-1].append(value_217)
                        value_218 = local_t2p_l2155_4d58ccb075_214
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_217, value_219)
                        _stmt_stack[-1].append(value_220)
                        local_t2p_l2156_3417de69d5_220 = value_220
                        _roots.scopes[-1].append(local_t2p_l2156_3417de69d5_220)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_222 = local_t2p_l2156_3417de69d5_220
                    value_223 = _Cell(value_222)
                    _stmt_stack[-1].append(value_223)
                    value_224 = local_t2p_l2154_e34bf3a406_207
                    value_225 = _Cell(value_224)
                    _stmt_stack[-1].append(value_225)
                    value_226 = local_t2p_l2155_4d58ccb075_214
                    value_227 = _Cell(value_226)
                    _stmt_stack[-1].append(value_227)
                    with _roots.heap.scope_context:
                        try:
                            value_228 = local_t2p_l2137_bb41b57ae8_3.get()
                            value_229 = _Cell(value_228)
                            value_230 = local_t2p_l2138_70ba8f31e4_4.get()
                            value_231 = _Cell(value_230)
                            value_232 = _Vector([value_229, value_231], 2)
                            local_t2p_l2157_93a8b1c3f5_232 = _roots.bind(_Cell(value_232))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_234 = _roots.keep(local_t2p_l2157_93a8b1c3f5_232)
                        value_235 = value_234
                    value_236 = _Cell(value_235)
                    _stmt_stack[-1].append(value_236)
                    value_237 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_223, value_225, value_227, value_236)
                    _stmt_stack[-1].append(value_237)
                    value_238 = value_237
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_239 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_239)
                raise _Return(value_239)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9c6827c428 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9c6827c428(state, local_t2p_l2179_f924bfa8a1_0, local_t2p_l2180_de97ee5f90_1, local_t2p_l2181_74553be107_2, local_t2p_l2182_0f3b409b9e_3, local_t2p_l2183_8bc93859a1_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9c6827c428"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c6827c428, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c6827c428:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c6827c428 = True
    with state._heap.frame(state, (local_t2p_l2179_f924bfa8a1_0, local_t2p_l2180_de97ee5f90_1, local_t2p_l2181_74553be107_2, local_t2p_l2182_0f3b409b9e_3, local_t2p_l2183_8bc93859a1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2183_8bc93859a1_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2184_9f42a4bd69_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2184_9f42a4bd69_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2184_9f42a4bd69_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2184_9f42a4bd69_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2183_8bc93859a1_4.get()
                                local_t2p_l2185_58c475bb7c_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2185_58c475bb7c_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2186_5ac137252b_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2186_5ac137252b_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("cuid2")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2187_98a3ab2c70_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2187_98a3ab2c70_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2185_58c475bb7c_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2186_5ac137252b_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2187_98a3ab2c70_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l2187_98a3ab2c70_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2184_9f42a4bd69_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2188_503b36c4b5_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2188_503b36c4b5_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2188_503b36c4b5_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2189_c95ce782d4_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2189_c95ce782d4_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2188_503b36c4b5_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2189_c95ce782d4_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2190_68946f6079_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2190_68946f6079_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2190_68946f6079_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2188_503b36c4b5_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2189_c95ce782d4_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2182_0f3b409b9e_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2183_8bc93859a1_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2191_fdd3f9dae6_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2191_fdd3f9dae6_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ff53bc6d54 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ff53bc6d54(state, local_t2p_l2213_3f617efb4d_0, local_t2p_l2214_f5d40c78d1_1, local_t2p_l2215_cc92003ec6_2, local_t2p_l2216_a79b808d12_3, local_t2p_l2217_917c6f84b1_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ff53bc6d54"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff53bc6d54, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff53bc6d54:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ff53bc6d54 = True
    with state._heap.frame(state, (local_t2p_l2213_3f617efb4d_0, local_t2p_l2214_f5d40c78d1_1, local_t2p_l2215_cc92003ec6_2, local_t2p_l2216_a79b808d12_3, local_t2p_l2217_917c6f84b1_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2217_917c6f84b1_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2218_286f39190c_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2218_286f39190c_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2218_286f39190c_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2218_286f39190c_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2217_917c6f84b1_4.get()
                                local_t2p_l2219_71a3c29293_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2219_71a3c29293_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2220_a1cb645d3d_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2220_a1cb645d3d_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("xid")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2221_8df52da5c4_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2221_8df52da5c4_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2219_71a3c29293_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2220_a1cb645d3d_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2221_8df52da5c4_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l2221_8df52da5c4_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2218_286f39190c_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2222_483c1c1ad0_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2222_483c1c1ad0_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2222_483c1c1ad0_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2223_9cfcc964e7_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2223_9cfcc964e7_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2222_483c1c1ad0_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2223_9cfcc964e7_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2224_9f4ab76236_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2224_9f4ab76236_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2224_9f4ab76236_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2222_483c1c1ad0_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2223_9cfcc964e7_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2216_a79b808d12_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2217_917c6f84b1_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2225_53e40170c7_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2225_53e40170c7_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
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
                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_79)
                return value_79
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2dababc25c = False
def fn____npm_cache_packages_e149b34141797f1bdf_2dababc25c(state, local_t2p_l2226_f180f521b0_0, local_t2p_l2227_2bd3d90331_1, local_t2p_l2228_f8682416b5_2, local_t2p_l2229_0b4e5c2943_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2dababc25c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2dababc25c, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2dababc25c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2dababc25c = True
    with state._heap.frame(state, (local_t2p_l2226_f180f521b0_0, local_t2p_l2227_2bd3d90331_1, local_t2p_l2228_f8682416b5_2, local_t2p_l2229_0b4e5c2943_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2229_0b4e5c2943_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2226_f180f521b0_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2227_2bd3d90331_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2229_0b4e5c2943_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2229_0b4e5c2943_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_ff53bc6d54(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3104e1c723 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3104e1c723(state, local_t2p_l2285_cb2d10ff71_0, local_t2p_l2286_8007a5bccd_1, local_t2p_l2287_275f1999bb_2, local_t2p_l2288_a507475d5f_3, local_t2p_l2289_1cf227b0d9_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3104e1c723"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3104e1c723, unit_0fd696333616, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3104e1c723:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3104e1c723 = True
    with state._heap.frame(state, (local_t2p_l2285_cb2d10ff71_0, local_t2p_l2286_8007a5bccd_1, local_t2p_l2287_275f1999bb_2, local_t2p_l2288_a507475d5f_3, local_t2p_l2289_1cf227b0d9_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2289_1cf227b0d9_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2290_6d1b98ad54_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2290_6d1b98ad54_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2290_6d1b98ad54_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2290_6d1b98ad54_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2289_1cf227b0d9_4.get()
                                local_t2p_l2291_f043f8c07b_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2291_f043f8c07b_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2292_b2ab7afeb7_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2292_b2ab7afeb7_22)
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
                                            value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                            _stmt_stack[-1].append(value_24)
                                            value_25 = _Cell(value_24)
                                            _stmt_stack[-1].append(value_25)
                                            value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                            _stmt_stack[-1].append(value_26)
                                            local_t2p_l2293_7ff8aea2ec_26 = value_26
                                            _roots.scopes[-1].append(local_t2p_l2293_7ff8aea2ec_26)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_28 = local_t2p_l2293_7ff8aea2ec_26
                                            value_29 = _Cell(value_28)
                                            _stmt_stack[-1].append(value_29)
                                            value_30 = "time"
                                            value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                            _stmt_stack[-1].append(value_31)
                                            value_32 = _Cell(value_31)
                                            _stmt_stack[-1].append(value_32)
                                            value_33 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_29, value_32)
                                            _stmt_stack[-1].append(value_33)
                                            local_t2p_l2294_fa6268923a_33 = value_33
                                            _roots.scopes[-1].append(local_t2p_l2294_fa6268923a_33)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_35 = local_t2p_l2293_7ff8aea2ec_26
                                            value_36 = _Cell(value_35)
                                            _stmt_stack[-1].append(value_36)
                                            value_37 = local_t2p_l2294_fa6268923a_33
                                            value_38 = _Cell(value_37)
                                            _stmt_stack[-1].append(value_38)
                                            value_39 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_36, value_38)
                                            _stmt_stack[-1].append(value_39)
                                            local_t2p_l2295_2ec9f2604d_39 = value_39
                                            _roots.scopes[-1].append(local_t2p_l2295_2ec9f2604d_39)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_41 = local_t2p_l2295_2ec9f2604d_39
                                        value_42 = _Cell(value_41)
                                        _stmt_stack[-1].append(value_42)
                                        value_43 = local_t2p_l2293_7ff8aea2ec_26
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = local_t2p_l2294_fa6268923a_33
                                        value_46 = _Cell(value_45)
                                        _stmt_stack[-1].append(value_46)
                                        def value_47():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_48 = local_t2p_l2289_1cf227b0d9_4.get()
                                                    value_49 = _Cell(value_48)
                                                    value_50 = _Vector([value_49], 1)
                                                    local_t2p_l2296_d3d0ec5a00_50 = _roots.bind(_Cell(value_50))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_52 = _roots.keep(local_t2p_l2296_d3d0ec5a00_50)
                                                value_53 = value_52
                                            return value_53
                                        value_54 = _roots.keep(value_47())
                                        value_55 = _Cell(value_54)
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_42, value_44, value_46, value_55)
                                        _stmt_stack[-1].append(value_56)
                                        value_57 = value_56
                                    local_t2p_l2297_0ef6dc4434_57 = value_57
                                    _roots.scopes[-1].append(local_t2p_l2297_0ef6dc4434_57)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_59 = local_t2p_l2291_f043f8c07b_19
                                    value_60 = _Cell(value_59)
                                    _stmt_stack[-1].append(value_60)
                                    value_61 = local_t2p_l2292_b2ab7afeb7_22
                                    value_62 = _Cell(value_61)
                                    _stmt_stack[-1].append(value_62)
                                    value_63 = local_t2p_l2297_0ef6dc4434_57
                                    value_64 = _Cell(value_63)
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = _Cell(True)
                                    _stmt_stack[-1].append(value_65)
                                    value_66 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_60, value_62, value_64, value_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_67 = local_t2p_l2297_0ef6dc4434_57
                                value_68 = value_67
                            value_69 = _roots.keep(value_68)
                        value_18 = value_69
                    else:
                        value_70 = local_t2p_l2290_6d1b98ad54_9
                        value_18 = value_70
                    value_71 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_72 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_74)
                        value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_73, value_74)
                        _stmt_stack[-1].append(value_75)
                        local_t2p_l2298_63e6832a76_75 = value_75
                        _roots.scopes[-1].append(local_t2p_l2298_63e6832a76_75)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_77 = local_t2p_l2298_63e6832a76_75
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = "init"
                        value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_78, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l2299_4284c996c6_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l2299_4284c996c6_82)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_84 = local_t2p_l2298_63e6832a76_75
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = local_t2p_l2299_4284c996c6_82
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_85, value_87)
                        _stmt_stack[-1].append(value_88)
                        local_t2p_l2300_4d77deacbf_88 = value_88
                        _roots.scopes[-1].append(local_t2p_l2300_4d77deacbf_88)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_90 = local_t2p_l2300_4d77deacbf_88
                    value_91 = _Cell(value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = local_t2p_l2298_63e6832a76_75
                    value_93 = _Cell(value_92)
                    _stmt_stack[-1].append(value_93)
                    value_94 = local_t2p_l2299_4284c996c6_82
                    value_95 = _Cell(value_94)
                    _stmt_stack[-1].append(value_95)
                    with _roots.heap.scope_context:
                        try:
                            value_96 = local_t2p_l2288_a507475d5f_3.get()
                            value_97 = _Cell(value_96)
                            value_98 = local_t2p_l2289_1cf227b0d9_4.get()
                            value_99 = _Cell(value_98)
                            value_100 = _Vector([value_97, value_99], 2)
                            local_t2p_l2301_c96c311476_100 = _roots.bind(_Cell(value_100))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_102 = _roots.keep(local_t2p_l2301_c96c311476_100)
                        value_103 = value_102
                    value_104 = _Cell(value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_91, value_93, value_95, value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = value_105
            except (_Return, _Thrown) as _stmt_error:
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
                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_107)
                return value_107
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9be203fece = False
def fn____npm_cache_packages_e149b34141797f1bdf_9be203fece(state, local_t2p_l2362_8e80d3f276_0, local_t2p_l2363_50fd08e87d_1, local_t2p_l2364_b0aa43fb22_2, local_t2p_l2365_28709fb8c6_3, local_t2p_l2366_fa80a698da_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9be203fece"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9be203fece, unit_0fd696333616, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9be203fece:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9be203fece = True
    with state._heap.frame(state, (local_t2p_l2362_8e80d3f276_0, local_t2p_l2363_50fd08e87d_1, local_t2p_l2364_b0aa43fb22_2, local_t2p_l2365_28709fb8c6_3, local_t2p_l2366_fa80a698da_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l2366_fa80a698da_4.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("pattern")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2367_4ccd34bbf2_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2367_4ccd34bbf2_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l2367_4ccd34bbf2_9
                    value_12 = value_11.tag
                    value_13 = value_12 == 0
                    value_14 = value_13
                    if not value_13:
                        value_15 = local_t2p_l2367_4ccd34bbf2_9
                        value_16 = value_15.tag
                        value_17 = value_16 == 1
                        value_14 = value_17
                    if value_14:
                        with _roots.heap.scope_context:
                            try:
                                value_19 = local_t2p_l2366_fa80a698da_4.get()
                                local_t2p_l2368_391cf6e2d5_19 = value_19
                                _roots.scopes[-1].append(local_t2p_l2368_391cf6e2d5_19)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_21 = "pattern"
                                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                                local_t2p_l2369_25b630f2fa_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l2369_25b630f2fa_22)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_24 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                                    _stmt_stack[-1].append(value_24)
                                    value_25 = _Cell(value_24)
                                    _stmt_stack[-1].append(value_25)
                                    value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_25)
                                    _stmt_stack[-1].append(value_26)
                                    value_27 = _Cell(value_26)
                                    _stmt_stack[-1].append(value_27)
                                    value_28 = _Cell("ipv6")
                                    _stmt_stack[-1].append(value_28)
                                    value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                    _stmt_stack[-1].append(value_29)
                                    local_t2p_l2370_461196f39a_29 = value_29
                                    _roots.scopes[-1].append(local_t2p_l2370_461196f39a_29)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_31 = local_t2p_l2368_391cf6e2d5_19
                                    value_32 = _Cell(value_31)
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = local_t2p_l2369_25b630f2fa_22
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = local_t2p_l2370_461196f39a_29
                                    value_36 = _Cell(value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(True)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_32, value_34, value_36, value_37)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_39 = local_t2p_l2370_461196f39a_29
                                value_40 = value_39
                            value_41 = _roots.keep(value_40)
                        value_18 = value_41
                    else:
                        value_42 = local_t2p_l2367_4ccd34bbf2_9
                        value_18 = value_42
                    value_43 = _roots.keep(value_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_44 = state.global____npm_cache_packages_e149b34141797f1bdf_5ea312309b.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell("$ZodStringFormat")
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_45, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l2371_133c64f571_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2371_133c64f571_47)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l2371_133c64f571_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "init"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l2372_3a7d05a3f5_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2372_3a7d05a3f5_54)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2371_133c64f571_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l2372_3a7d05a3f5_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l2373_178bcb7a1e_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l2373_178bcb7a1e_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l2373_178bcb7a1e_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l2371_133c64f571_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l2372_3a7d05a3f5_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        try:
                            value_68 = local_t2p_l2365_28709fb8c6_3.get()
                            value_69 = _Cell(value_68)
                            value_70 = local_t2p_l2366_fa80a698da_4.get()
                            value_71 = _Cell(value_70)
                            value_72 = _Vector([value_69, value_71], 2)
                            local_t2p_l2374_81b193bfd9_72 = _roots.bind(_Cell(value_72))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_74 = _roots.keep(local_t2p_l2374_81b193bfd9_72)
                        value_75 = value_74
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_79 = local_t2p_l2365_28709fb8c6_3.get()
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = _Cell("_zod")
                        _stmt_stack[-1].append(value_81)
                        value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                        _stmt_stack[-1].append(value_82)
                        local_t2p_l2375_4d6e20cb2e_82 = value_82
                        _roots.scopes[-1].append(local_t2p_l2375_4d6e20cb2e_82)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_84 = "check"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        local_t2p_l2376_82adad8ebe_85 = value_85
                        _roots.scopes[-1].append(local_t2p_l2376_82adad8ebe_85)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_87 = _Cell("")
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(1.0)
                            _stmt_stack[-1].append(value_88)
                            value_89 = _Cell("(payload) => {\n        if (!isValidIPv6(payload.value)) {\n            payload.issues.push({\n                code: \"invalid_format\",\n                format: \"ipv6\",\n                input: payload.value,\n                inst,\n                continue: !def.abort,\n            });\n        }\n    }")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(False)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(True)
                            _stmt_stack[-1].append(value_91)
                            value_92 = local_t2p_l2365_28709fb8c6_3.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = local_t2p_l2366_fa80a698da_4.get()
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            def value_96(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_05d2a63ce9(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_97 = capture0.get()
                                    value_98 = _storage._copy_e18b50ad06c684(value_97, True)
                                    value_99 = _Cell(value_98)
                                    value_100 = capture1.get()
                                    value_101 = _storage._copy_e18b50ad06c684(value_100, True)
                                    value_102 = _Cell(value_101)
                                    return value_96(value_99, value_102)
                                return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_05d2a63ce9, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_05d2a63ce9), (state, capture0, capture1,))
                            value_103 = _roots.keep(value_96(value_93, value_95))
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_87, value_88, value_89, value_90, value_91, value_104)
                            _stmt_stack[-1].append(value_105)
                            local_t2p_l2377_fdca215500_105 = value_105
                            _roots.scopes[-1].append(local_t2p_l2377_fdca215500_105)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_107 = local_t2p_l2375_4d6e20cb2e_82
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l2376_82adad8ebe_85
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = local_t2p_l2377_fdca215500_105
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(True)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_108, value_110, value_112, value_113)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = local_t2p_l2377_fdca215500_105
                        value_116 = value_115
                    value_117 = _roots.keep(value_116)
            except (_Return, _Thrown) as _stmt_error:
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
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_118)
                return value_118
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc7b862f9f = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc7b862f9f(state, local_t2p_l2399_59d403042f_0, local_t2p_l2400_f66aabf3ee_1, local_t2p_l2401_867febf691_2, local_t2p_l2402_533fd0da7e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc7b862f9f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc7b862f9f, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc7b862f9f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc7b862f9f = True
    with state._heap.frame(state, (local_t2p_l2399_59d403042f_0, local_t2p_l2400_f66aabf3ee_1, local_t2p_l2401_867febf691_2, local_t2p_l2402_533fd0da7e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2402_533fd0da7e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2399_59d403042f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2400_f66aabf3ee_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2402_533fd0da7e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2402_533fd0da7e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_1272442f65(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6(state, local_t2p_l2528_f74761ad30_0, local_t2p_l2529_a37789ac0e_1, local_t2p_l2530_56ff12cf1a_2, local_t2p_l2531_6034daefbf_3, local_t2p_l2532_1399c4c736_4, local_t2p_l2533_5b7605ef2d_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_57eecde9c6 = True
    with state._heap.frame(state, (local_t2p_l2528_f74761ad30_0, local_t2p_l2529_a37789ac0e_1, local_t2p_l2530_56ff12cf1a_2, local_t2p_l2531_6034daefbf_3, local_t2p_l2532_1399c4c736_4, local_t2p_l2533_5b7605ef2d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2528_f74761ad30_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2529_a37789ac0e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2533_5b7605ef2d_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2530_56ff12cf1a_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2531_6034daefbf_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2533_5b7605ef2d_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_f8634a26ba(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aa52dbe0fc = False
def fn____npm_cache_packages_e149b34141797f1bdf_aa52dbe0fc(state, local_t2p_l2667_ed06f3093e_0, local_t2p_l2668_88db75a495_1, local_t2p_l2669_51c0d98159_2, local_t2p_l2670_63dc496705_3, local_t2p_l2671_a152dd866f_4, local_t2p_l2672_71cba14d80_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aa52dbe0fc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa52dbe0fc, unit_232313f05355, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d2a563a02b60, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa52dbe0fc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aa52dbe0fc = True
    with state._heap.frame(state, (local_t2p_l2667_ed06f3093e_0, local_t2p_l2668_88db75a495_1, local_t2p_l2669_51c0d98159_2, local_t2p_l2670_63dc496705_3, local_t2p_l2671_a152dd866f_4, local_t2p_l2672_71cba14d80_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:22929")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isValidJWT")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function isValidJWT(token, algorithm = null) {\n    try {\n        const tokensParts = token.split(\".\");\n        if (tokensParts.length !== 3)\n            return false;\n        const [header] = tokensParts;\n        if (!header)\n            return false;\n        // @ts-ignore\n        const parsedHeader = JSON.parse(atob(header));\n        if (\"typ\" in parsedHeader && parsedHeader?.typ !== \"JWT\")\n            return false;\n        if (!parsedHeader.alg)\n            return false;\n        if (algorithm && (!(\"alg\" in parsedHeader) || parsedHeader.alg !== algorithm))\n            return false;\n        return true;\n    }\n    catch {\n        return false;\n    }\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_c545000be5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_c545000be5, invoke, clone, state._function_code(unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_c545000be5), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2672_71cba14d80_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("value")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l2668_88db75a495_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("alg")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _roots.keep(_Vector([value_24, value_29], 2))
                        local_t2p_l2673_d95e56851b_30 = _roots.bind(_Cell(value_30))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_32 = _roots.keep(local_t2p_l2673_d95e56851b_30)
                    value_33 = value_32
                value_34 = _Cell(value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell("isValidJWT")
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell(True)
                _stmt_stack[-1].append(value_36)
                value_37 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_34, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                if value_39:
                    try:
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_40)
                        return value_40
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
                        value_41 = local_t2p_l2672_71cba14d80_5.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("issues")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2674_2ea4419074_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2674_2ea4419074_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l2674_2ea4419074_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = "push"
                        value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_47, value_50)
                        _stmt_stack[-1].append(value_51)
                        local_t2p_l2675_9c086e6359_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l2675_9c086e6359_51)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_53 = local_t2p_l2674_2ea4419074_44
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = local_t2p_l2675_9c086e6359_51
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                        _stmt_stack[-1].append(value_57)
                        local_t2p_l2676_d621fb9f8b_57 = value_57
                        _roots.scopes[-1].append(local_t2p_l2676_d621fb9f8b_57)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_59 = local_t2p_l2676_d621fb9f8b_57
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    value_61 = local_t2p_l2674_2ea4419074_44
                    value_62 = _Cell(value_61)
                    _stmt_stack[-1].append(value_62)
                    value_63 = local_t2p_l2675_9c086e6359_51
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_65 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_65)
                                    local_t2p_l2677_c0b0a795d2_65 = value_65
                                    _roots.scopes[-1].append(local_t2p_l2677_c0b0a795d2_65)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_67 = local_t2p_l2677_c0b0a795d2_65
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell("code")
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = "invalid_format"
                                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_68, value_69, value_72)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_74 = local_t2p_l2677_c0b0a795d2_65
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell("format")
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = "jwt"
                                    value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_75, value_76, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_81 = local_t2p_l2677_c0b0a795d2_65
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell("input")
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = local_t2p_l2672_71cba14d80_5.get()
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _Cell("value")
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = _Cell(value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_83, value_88)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_90 = local_t2p_l2677_c0b0a795d2_65
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = _Cell("inst")
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = local_t2p_l2667_ed06f3093e_0.get()
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _Cell(value_93)
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_94)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_96 = local_t2p_l2677_c0b0a795d2_65
                                    value_97 = _Cell(value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell("continue")
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = local_t2p_l2668_88db75a495_1.get()
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("abort")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_100, value_101)
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_103)
                                    value_105 = not (value_104)
                                    value_106 = value_105
                                    value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_97, value_98, value_108)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_110 = local_t2p_l2677_c0b0a795d2_65
                                value_111 = value_110
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = _roots.keep(_Vector([value_112], 1))
                            local_t2p_l2678_e604e47136_113 = _roots.bind(_Cell(value_113))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_115 = _roots.keep(local_t2p_l2678_e604e47136_113)
                        value_116 = value_115
                    value_117 = _Cell(value_116)
                    _stmt_stack[-1].append(value_117)
                    value_118 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_60, value_62, value_64, value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = value_118
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4521314630 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4521314630(state, local_t2p_l2819_d2f4277c5f_0, local_t2p_l2820_10ff7550bc_1, local_t2p_l2821_4a8e970189_2, local_t2p_l2822_87e959a3f5_3, local_t2p_l2823_0fa3890b04_4, local_t2p_l2824_d54d396d1b_5, local_t2p_l2825_7f01bf7a72_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4521314630"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4521314630, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4521314630:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4521314630 = True
    with state._heap.frame(state, (local_t2p_l2819_d2f4277c5f_0, local_t2p_l2820_10ff7550bc_1, local_t2p_l2821_4a8e970189_2, local_t2p_l2822_87e959a3f5_3, local_t2p_l2823_0fa3890b04_4, local_t2p_l2824_d54d396d1b_5, local_t2p_l2825_7f01bf7a72_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("input")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2826_4d5ee6d41e_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2826_4d5ee6d41e_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l2820_10ff7550bc_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("coerce")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    with _roots.heap.statement_context:
                        value_18 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_20 = local_t2p_l2824_d54d396d1b_5.get()
                                            local_t2p_l2827_437ffdb266_20 = _roots.bind(_Cell(value_20))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_22 = "value"
                                            value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                                            local_t2p_l2828_43e9d7cc39_23 = _roots.bind(_Cell(value_23))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_25():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_26 = _Cell("Boolean")
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = _Cell(True)
                                                    _stmt_stack[-1].append(value_27)
                                                    value_28 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_26, value_27)
                                                    _stmt_stack[-1].append(value_28)
                                                    value_29 = _Cell(value_28)
                                                    _stmt_stack[-1].append(value_29)
                                                    value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_30)
                                                    value_31 = _Cell(value_30)
                                                    _stmt_stack[-1].append(value_31)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_32 = local_t2p_l2824_d54d396d1b_5.get()
                                                            _stmt_stack[-1].append(value_32)
                                                            value_33 = _Cell(value_32)
                                                            _stmt_stack[-1].append(value_33)
                                                            value_34 = _Cell("value")
                                                            _stmt_stack[-1].append(value_34)
                                                            value_35 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_33, value_34)
                                                            _stmt_stack[-1].append(value_35)
                                                            value_36 = _Cell(value_35)
                                                            _stmt_stack[-1].append(value_36)
                                                            value_37 = _roots.keep(_Vector([value_36], 1))
                                                            local_t2p_l2829_46c3f3d9ea_37 = _roots.bind(_Cell(value_37))
                                                        value_39 = _roots.keep(local_t2p_l2829_46c3f3d9ea_37)
                                                        value_40 = value_39
                                                    value_41 = _Cell(value_40)
                                                    _stmt_stack[-1].append(value_41)
                                                    value_42 = _Cell("Boolean")
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _Cell(True)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_29, value_31, value_41, value_42, value_43)
                                                    _stmt_stack[-1].append(value_44)
                                                    local_t2p_l2830_06e9b8a91d_44 = value_44
                                                    _roots.scopes[-1].append(local_t2p_l2830_06e9b8a91d_44)
                                                _stmt_stack.append([])
                                                try:
                                                    value_46 = local_t2p_l2827_437ffdb266_20.get()
                                                    _stmt_stack[-1].append(value_46)
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = local_t2p_l2828_43e9d7cc39_23.get()
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = _Cell(value_48)
                                                    _stmt_stack[-1].append(value_49)
                                                    value_50 = local_t2p_l2830_06e9b8a91d_44
                                                    value_51 = _Cell(value_50)
                                                    _stmt_stack[-1].append(value_51)
                                                    value_52 = _Cell(True)
                                                    _stmt_stack[-1].append(value_52)
                                                    value_53 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_47, value_49, value_51, value_52)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_54 = local_t2p_l2830_06e9b8a91d_44
                                                value_55 = value_54
                                            return value_55
                                        value_56 = _roots.keep(value_25())
                                        value_57 = value_56
                            except _Thrown as value_19:
                                if value_19.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2831_ff698e289d_57 = _roots.bind(_Cell(value_19.value))
                                else:
                                    raise
                        except BaseException as value_19:
                            value_18 = value_19
                        if not isinstance(value_18, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_18):
                                    pass
                            except BaseException as value_19:
                                value_18 = value_19
                        if value_18 is not None:
                            raise value_18
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l2826_4d5ee6d41e_10
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = local_t2p_l2824_d54d396d1b_5.get()
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("value")
                _stmt_stack[-1].append(value_63)
                value_64 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_62, value_63)
                _stmt_stack[-1].append(value_64)
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_60, value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_67 = local_t2p_l2826_4d5ee6d41e_10
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_70)
                value_72 = value_71
                value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = "boolean"
                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_74, value_77)
                value_79 = value_78
                value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_79,))
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_81)
                if value_82:
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l2824_d54d396d1b_5.get()
                        _stmt_stack[-1].append(value_83)
                        raise _Return(value_83)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_84 = local_t2p_l2824_d54d396d1b_5.get()
                        _stmt_stack[-1].append(value_84)
                        value_85 = _Cell(value_84)
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell("issues")
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_85, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l2832_bc805943a5_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l2832_bc805943a5_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l2832_bc805943a5_87
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = "push"
                        value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_90, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l2833_48273588a6_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l2833_48273588a6_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l2832_bc805943a5_87
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = local_t2p_l2833_48273588a6_94
                        value_99 = _Cell(value_98)
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_97, value_99)
                        _stmt_stack[-1].append(value_100)
                        local_t2p_l2834_9e271826bf_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l2834_9e271826bf_100)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_102 = local_t2p_l2834_9e271826bf_100
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = local_t2p_l2832_bc805943a5_87
                    value_105 = _Cell(value_104)
                    _stmt_stack[-1].append(value_105)
                    value_106 = local_t2p_l2833_48273588a6_94
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_108 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_108)
                                    local_t2p_l2835_b54cb63013_108 = value_108
                                    _roots.scopes[-1].append(local_t2p_l2835_b54cb63013_108)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_110 = local_t2p_l2835_b54cb63013_108
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = _Cell("expected")
                                    _stmt_stack[-1].append(value_112)
                                    value_113 = "boolean"
                                    value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell(value_114)
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_111, value_112, value_115)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_117 = local_t2p_l2835_b54cb63013_108
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _Cell("code")
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = "invalid_type"
                                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = _Cell(value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_118, value_119, value_122)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_124 = local_t2p_l2835_b54cb63013_108
                                    value_125 = _Cell(value_124)
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell("input")
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = local_t2p_l2826_4d5ee6d41e_10
                                    value_128 = _Cell(value_127)
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_128)
                                    _stmt_stack[-1].append(value_129)
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_125, value_126, value_130)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_132 = local_t2p_l2835_b54cb63013_108
                                    value_133 = _Cell(value_132)
                                    _stmt_stack[-1].append(value_133)
                                    value_134 = _Cell("inst")
                                    _stmt_stack[-1].append(value_134)
                                    value_135 = local_t2p_l2819_d2f4277c5f_0.get()
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell(value_135)
                                    _stmt_stack[-1].append(value_136)
                                    value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_133, value_134, value_136)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_138 = local_t2p_l2835_b54cb63013_108
                                value_139 = value_138
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _roots.keep(_Vector([value_140], 1))
                            local_t2p_l2836_8b350e58bf_141 = _roots.bind(_Cell(value_141))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_143 = _roots.keep(local_t2p_l2836_8b350e58bf_141)
                        value_144 = value_143
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_103, value_105, value_107, value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = value_146
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_148 = local_t2p_l2824_d54d396d1b_5.get()
                _stmt_stack[-1].append(value_148)
                raise _Return(value_148)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_149)
                raise _Return(value_149)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4(state, local_t2p_l2837_08f82a80b7_0, local_t2p_l2838_670635f262_1, local_t2p_l2839_c79ffa820d_2, local_t2p_l2840_81ff64ef66_3, local_t2p_l2841_db0f8ef34d_4, local_t2p_l2842_8fdfd07cf8_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4 = True
    with state._heap.frame(state, (local_t2p_l2837_08f82a80b7_0, local_t2p_l2838_670635f262_1, local_t2p_l2839_c79ffa820d_2, local_t2p_l2840_81ff64ef66_3, local_t2p_l2841_db0f8ef34d_4, local_t2p_l2842_8fdfd07cf8_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2837_08f82a80b7_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2838_670635f262_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2842_8fdfd07cf8_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2839_c79ffa820d_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2840_81ff64ef66_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2842_8fdfd07cf8_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2842_8fdfd07cf8_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn____npm_cache_packages_e149b34141797f1bdf_4521314630(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5f30946e = False
def fn____npm_cache_packages_e149b34141797f1bdf_ab5f30946e(state, local_t2p_l2971_c8a9e9d2c3_0, local_t2p_l2972_0f3ca9c1b4_1, local_t2p_l2973_800e7dcfd4_2, local_t2p_l2974_b2c5e57c59_3, local_t2p_l2975_9375acc5e4_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ab5f30946e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5f30946e, unit_0fd696333616, unit_31a6101285ef, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5f30946e:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ab5f30946e = True
    with state._heap.frame(state, (local_t2p_l2971_c8a9e9d2c3_0, local_t2p_l2972_0f3ca9c1b4_1, local_t2p_l2973_800e7dcfd4_2, local_t2p_l2974_b2c5e57c59_3, local_t2p_l2975_9375acc5e4_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2976_bea3835ac1_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2976_bea3835ac1_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2976_bea3835ac1_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2977_4caf908b11_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2977_4caf908b11_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2976_bea3835ac1_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2977_4caf908b11_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2978_0c2ec2ebfe_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2978_0c2ec2ebfe_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2978_0c2ec2ebfe_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2976_bea3835ac1_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2977_4caf908b11_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2974_b2c5e57c59_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l2975_9375acc5e4_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l2979_e598ed5474_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2979_e598ed5474_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_41 = local_t2p_l2974_b2c5e57c59_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2980_0caf4e797e_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2980_0caf4e797e_44)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_46 = "pattern"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l2981_b24843ea65_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2981_b24843ea65_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("undefined")
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            local_t2p_l2982_bd5ce9c8b0_54 = value_54
                            _roots.scopes[-1].append(local_t2p_l2982_bd5ce9c8b0_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l2980_0caf4e797e_44
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l2981_b24843ea65_47
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2982_bd5ce9c8b0_54
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(True)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_57, value_59, value_61, value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = local_t2p_l2982_bd5ce9c8b0_54
                        value_65 = value_64
                    value_66 = _roots.keep(value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_67 = local_t2p_l2974_b2c5e57c59_3.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("_zod")
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l2983_3faeab1e86_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l2983_3faeab1e86_70)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = "values"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        local_t2p_l2984_cbe4bb373e_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l2984_cbe4bb373e_73)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_75 = _Cell("Set")
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(True)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_75, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_79 = _Cell("undefined")
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell(True)
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_79, value_80)
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = _roots.keep(_Vector([value_82], 1))
                                            local_t2p_l2985_684f23c99a_83 = _roots.bind(_Cell(value_83))
                                        value_85 = _roots.keep(local_t2p_l2985_684f23c99a_83)
                                        value_86 = value_85
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = _roots.keep(_Vector([value_89], 1))
                                    local_t2p_l2986_928f54bfa2_90 = _roots.bind(_Cell(value_90))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_92 = _roots.keep(local_t2p_l2986_928f54bfa2_90)
                                value_93 = value_92
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_78, value_94)
                            _stmt_stack[-1].append(value_95)
                            local_t2p_l2987_500d4e8520_95 = value_95
                            _roots.scopes[-1].append(local_t2p_l2987_500d4e8520_95)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_97 = local_t2p_l2983_3faeab1e86_70
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l2984_cbe4bb373e_73
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l2987_500d4e8520_95
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(True)
                            _stmt_stack[-1].append(value_103)
                            value_104 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_98, value_100, value_102, value_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_105 = local_t2p_l2987_500d4e8520_95
                        value_106 = value_105
                    value_107 = _roots.keep(value_106)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_108 = local_t2p_l2974_b2c5e57c59_3.get()
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell("_zod")
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_109, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l2988_e06f566516_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l2988_e06f566516_111)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_113 = "parse"
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                        local_t2p_l2989_ac45644fe9_114 = value_114
                        _roots.scopes[-1].append(local_t2p_l2989_ac45644fe9_114)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_116 = _Cell("")
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(2.0)
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell("(payload, _ctx) => {\n        const input = payload.value;\n        if (typeof input === \"undefined\")\n            return payload;\n        payload.issues.push({\n            expected: \"undefined\",\n            code: \"invalid_type\",\n            input,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(False)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(True)
                            _stmt_stack[-1].append(value_120)
                            value_121 = local_t2p_l2974_b2c5e57c59_3.get()
                            _stmt_stack[-1].append(value_121)
                            value_122 = _Cell(value_121)
                            _stmt_stack[-1].append(value_122)
                            def value_123(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_24325c5981(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_124 = capture0.get()
                                    value_125 = _storage._copy_e18b50ad06c684(value_124, True)
                                    value_126 = _Cell(value_125)
                                    return value_123(value_126)
                                return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_24325c5981, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_24325c5981), (state, capture0,))
                            value_127 = _roots.keep(value_123(value_122))
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_116, value_117, value_118, value_119, value_120, value_128)
                            _stmt_stack[-1].append(value_129)
                            local_t2p_l2990_f665050296_129 = value_129
                            _roots.scopes[-1].append(local_t2p_l2990_f665050296_129)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_131 = local_t2p_l2988_e06f566516_111
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = local_t2p_l2989_ac45644fe9_114
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l2990_f665050296_129
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(True)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_132, value_134, value_136, value_137)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_139 = local_t2p_l2990_f665050296_129
                        value_140 = value_139
                    value_141 = _roots.keep(value_140)
            except (_Return, _Thrown) as _stmt_error:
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
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_142)
                return value_142
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a14d2e9675 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a14d2e9675(state, local_t2p_l3289_9e43a8427a_0, local_t2p_l3290_a0e75e4445_1, local_t2p_l3291_be3d168630_2, local_t2p_l3292_0ac763669d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a14d2e9675"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a14d2e9675, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a14d2e9675:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a14d2e9675 = True
    with state._heap.frame(state, (local_t2p_l3289_9e43a8427a_0, local_t2p_l3290_a0e75e4445_1, local_t2p_l3291_be3d168630_2, local_t2p_l3292_0ac763669d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3292_0ac763669d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("Set")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(True)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_6, value_10)
                value_12 = value_11
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_14)
                if value_15:
                    value_17 = local_t2p_l3292_0ac763669d_3.get()
                    _stmt_stack[-1].append(value_17)
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = _Cell("size")
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                    _stmt_stack[-1].append(value_20)
                    value_16 = value_20
                else:
                    value_21 = 1.0
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_21,))
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsNegate_156305____a233fc5b99(state, value_23)
                    _stmt_stack[-1].append(value_24)
                    value_16 = value_24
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4(state, local_t2p_l3297_4ae10a3053_0, local_t2p_l3298_24bdbc7fc2_1, local_t2p_l3299_adbb96c145_2, local_t2p_l3300_7db9375bac_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c70d4b73a4 = True
    with state._heap.frame(state, (local_t2p_l3297_4ae10a3053_0, local_t2p_l3298_24bdbc7fc2_1, local_t2p_l3299_adbb96c145_2, local_t2p_l3300_7db9375bac_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3298_24bdbc7fc2_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3300_7db9375bac_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3297_4ae10a3053_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3300_7db9375bac_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3300_7db9375bac_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3300_7db9375bac_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_938a04d863(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa(state, local_t2p_l3421_74c0d8045e_0, local_t2p_l3422_775086789b_1, local_t2p_l3423_845dd0b560_2, local_t2p_l3424_d24daca6a5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf1b07bcaa = True
    with state._heap.frame(state, (local_t2p_l3421_74c0d8045e_0, local_t2p_l3422_775086789b_1, local_t2p_l3423_845dd0b560_2, local_t2p_l3424_d24daca6a5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3422_775086789b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3424_d24daca6a5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3421_74c0d8045e_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3424_d24daca6a5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3424_d24daca6a5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3424_d24daca6a5_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3424_d24daca6a5_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = local_t2p_l3424_d24daca6a5_3.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(4.0)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = local_t2p_l3424_d24daca6a5_3.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(5.0)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_50f440a739(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30, value_35, value_40)
                _stmt_stack[-1].append(value_41)
                _roots.operands[0].append(value_41)
                return value_41
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_342fbcbbc9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_342fbcbbc9(state, local_t2p_l3444_f1d2d15340_0, local_t2p_l3445_fef477ac8b_1, local_t2p_l3446_624f51f0cd_2, local_t2p_l3447_fb377e4c0a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_342fbcbbc9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_342fbcbbc9, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_342fbcbbc9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_342fbcbbc9 = True
    with state._heap.frame(state, (local_t2p_l3444_f1d2d15340_0, local_t2p_l3445_fef477ac8b_1, local_t2p_l3446_624f51f0cd_2, local_t2p_l3447_fb377e4c0a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_5 = local_t2p_l3444_f1d2d15340_0.get()
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_6)
                return value_6
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_947c361689 = False
def fn____npm_cache_packages_e149b34141797f1bdf_947c361689(state, local_t2p_l3480_6338e68385_0, local_t2p_l3481_3b3fd71662_1, local_t2p_l3482_dd2b0a5e65_2, local_t2p_l3483_3c1bd7feed_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_947c361689"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_947c361689, unit_2128f912f635, unit_232313f05355, unit_8bbb157562b1, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_947c361689:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_947c361689 = True
    with state._heap.frame(state, (local_t2p_l3480_6338e68385_0, local_t2p_l3481_3b3fd71662_1, local_t2p_l3482_dd2b0a5e65_2, local_t2p_l3483_3c1bd7feed_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:35017")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("normalizeDef")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(1.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("function normalizeDef(def) {\n    const keys = Object.keys(def.shape);\n    const ownSymbols = Object.getOwnPropertySymbols(def.shape);\n    const symbolKeys = ownSymbols.length ? ownSymbols : NO_SYMBOL_KEYS;\n    // aliases `keys` when there are no symbols, so a string-only shape keeps one array\n    const allKeys = symbolKeys.length ? [...keys, ...symbolKeys] : keys;\n    for (const k of allKeys) {\n        if (!def.shape?.[k]?._zod?.traits?.has(\"$ZodType\")) {\n            throw new Error(`Invalid element at key \"${String(k)}\": expected a Zod schema`);\n        }\n    }\n    const okeys = util.optionalKeys(def.shape);\n    return {\n        ...def,\n        allKeys,\n        symbolKeys,\n        // string-only: handleCatchall matches it against `for...in`, which never yields a symbol\n        keySet: new Set(keys),\n        numKeys: keys.length,\n        optionalKeys: new Set(okeys),\n    };\n}")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_9b6e195a6f), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    try:
                        value_18 = local_t2p_l3480_6338e68385_0.get()
                        value_19 = _Cell(value_18)
                        value_20 = _Vector([value_19], 1)
                        local_t2p_l3484_e0dc724026_20 = _roots.bind(_Cell(value_20))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_22 = _roots.keep(local_t2p_l3484_e0dc724026_20)
                    value_23 = value_22
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("normalizeDef")
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(True)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_24, value_25, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bedf30c1e9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bedf30c1e9(state, local_t2p_l3705_091cac394d_0, local_t2p_l3706_1a7809a3b3_1, local_t2p_l3707_8e6f85028d_2, local_t2p_l3708_46c61a7bf1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bedf30c1e9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bedf30c1e9, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bedf30c1e9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bedf30c1e9 = True
    with state._heap.frame(state, (local_t2p_l3705_091cac394d_0, local_t2p_l3706_1a7809a3b3_1, local_t2p_l3707_8e6f85028d_2, local_t2p_l3708_46c61a7bf1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "shape["
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3708_46c61a7bf1_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_7, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = "]._zod.run({ value: input["
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3708_46c61a7bf1_3.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = "], issues: [] }, ctx)"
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
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_13, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_722c8cb03e = False
def fn____npm_cache_packages_e149b34141797f1bdf_722c8cb03e(state, local_t2p_l4012_59799e1755_0, local_t2p_l4013_213f19be97_1, local_t2p_l4014_ca4dec885d_2, local_t2p_l4015_896f53eff5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_722c8cb03e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_722c8cb03e, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_722c8cb03e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_722c8cb03e = True
    with state._heap.frame(state, (local_t2p_l4012_59799e1755_0, local_t2p_l4013_213f19be97_1, local_t2p_l4014_ca4dec885d_2, local_t2p_l4015_896f53eff5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4015_896f53eff5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("_zod")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("values")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52(state, local_t2p_l4016_97cbceb547_0, local_t2p_l4017_fed8cff19c_1, local_t2p_l4018_88131d7806_2, local_t2p_l4019_610aa29589_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4d4f982c52 = True
    with state._heap.frame(state, (local_t2p_l4016_97cbceb547_0, local_t2p_l4017_fed8cff19c_1, local_t2p_l4018_88131d7806_2, local_t2p_l4019_610aa29589_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4019_610aa29589_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4016_97cbceb547_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4017_fed8cff19c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4019_610aa29589_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_722c8cb03e(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad = False
def fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad(state, local_t2p_l4231_f8f19fe226_0, local_t2p_l4232_cbca53041f_1, local_t2p_l4233_c7cb9f66cb_2, local_t2p_l4234_16a7da340c_3, local_t2p_l4235_1784fe8546_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_90397a65ad = True
    with state._heap.frame(state, (local_t2p_l4231_f8f19fe226_0, local_t2p_l4232_cbca53041f_1, local_t2p_l4233_c7cb9f66cb_2, local_t2p_l4234_16a7da340c_3, local_t2p_l4235_1784fe8546_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4231_f8f19fe226_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4235_1784fe8546_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4232_cbca53041f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4233_c7cb9f66cb_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4235_1784fe8546_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_e23bf30a64(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a = False
def fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a(state, local_t2p_l4297_842e97df38_0, local_t2p_l4298_4e0839c57d_1, local_t2p_l4299_c7f88130e9_2, local_t2p_l4300_0890868588_3, local_t2p_l4301_41b7b18b3e_4, local_t2p_l4302_b83e4fafd0_5, local_t2p_l4303_c00054f792_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9d8623549a = True
    with state._heap.frame(state, (local_t2p_l4297_842e97df38_0, local_t2p_l4298_4e0839c57d_1, local_t2p_l4299_c7f88130e9_2, local_t2p_l4300_0890868588_3, local_t2p_l4301_41b7b18b3e_4, local_t2p_l4302_b83e4fafd0_5, local_t2p_l4303_c00054f792_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4297_842e97df38_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4298_4e0839c57d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4299_c7f88130e9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4303_c00054f792_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4300_0890868588_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l4301_41b7b18b3e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l4303_c00054f792_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4303_c00054f792_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_e72cca3a0e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a14d51c56 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a14d51c56(state, local_t2p_l4320_69d8ca7aeb_0, local_t2p_l4321_d87744cfc1_1, local_t2p_l4322_3f0f56b7c1_2, local_t2p_l4323_656f5dfdcb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a14d51c56"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a14d51c56, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a14d51c56:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a14d51c56 = True
    with state._heap.frame(state, (local_t2p_l4320_69d8ca7aeb_0, local_t2p_l4321_d87744cfc1_1, local_t2p_l4322_3f0f56b7c1_2, local_t2p_l4323_656f5dfdcb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4323_656f5dfdcb_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4320_69d8ca7aeb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4321_d87744cfc1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4323_656f5dfdcb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l4323_656f5dfdcb_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_1a5fcaa221(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_97b4985d31 = False
def fn____npm_cache_packages_e149b34141797f1bdf_97b4985d31(state, local_t2p_l4571_9dff60c1c3_0, local_t2p_l4572_7b752aff0a_1, local_t2p_l4573_e8eed5d047_2, local_t2p_l4574_1c62f61de2_3, local_t2p_l4575_36995dc953_4, local_t2p_l4576_b7de41d094_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_97b4985d31"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_97b4985d31, unit_232313f05355, unit_31bab27ef392, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_51fda80c043a, unit_73e301235121, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b2f09dbb9d56, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_97b4985d31:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_97b4985d31 = True
    with state._heap.frame(state, (local_t2p_l4571_9dff60c1c3_0, local_t2p_l4572_7b752aff0a_1, local_t2p_l4573_e8eed5d047_2, local_t2p_l4574_1c62f61de2_3, local_t2p_l4575_36995dc953_4, local_t2p_l4576_b7de41d094_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("input")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l4577_d04a71739e_9 = value_9
                _roots.scopes[-1].append(local_t2p_l4577_d04a71739e_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("left")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l4578_cfcb481626_13 = _roots.bind(_Cell(value_13))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("right")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l4579_3b74ec5157_17 = _roots.bind(_Cell(value_17))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = _Cell("async")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l4580_6ed740489d_21 = value_21
                _roots.scopes[-1].append(local_t2p_l4580_6ed740489d_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l4577_d04a71739e_9
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l4575_36995dc953_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("value")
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
                value_31 = local_t2p_l4578_cfcb481626_13.get()
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_33 = local_t2p_l4571_9dff60c1c3_0.get()
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell(value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell("left")
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("_zod")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l4581_0c68212ae6_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l4581_0c68212ae6_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l4581_0c68212ae6_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "run"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l4582_84a9024757_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l4582_84a9024757_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l4581_0c68212ae6_39
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l4582_84a9024757_46
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l4583_be6be0ec77_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l4583_be6be0ec77_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l4583_be6be0ec77_52
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l4581_0c68212ae6_39
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l4582_84a9024757_46
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l4584_35a431e24c_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l4584_35a431e24c_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l4584_35a431e24c_60
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("value")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = local_t2p_l4577_d04a71739e_9
                                    value_66 = _Cell(value_65)
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_68)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_70 = local_t2p_l4584_35a431e24c_60
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell("issues")
                                    _stmt_stack[-1].append(value_72)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_73 = _Vector([], 0)
                                            local_t2p_l4585_bafb6f2d70_73 = _roots.bind(_Cell(value_73))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_75 = _roots.keep(local_t2p_l4585_bafb6f2d70_73)
                                        value_76 = value_75
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = _Cell(value_78)
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_71, value_72, value_79)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_81 = local_t2p_l4584_35a431e24c_60
                                value_82 = value_81
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = local_t2p_l4576_b7de41d094_5.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = _roots.keep(_Vector([value_83, value_85], 2))
                            local_t2p_l4586_95181e4f59_86 = _roots.bind(_Cell(value_86))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_88 = _roots.keep(local_t2p_l4586_95181e4f59_86)
                        value_89 = value_88
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_90)
                    _stmt_stack[-1].append(value_91)
                    value_92 = value_91
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_32, value_93)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l4579_3b74ec5157_17.get()
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l4571_9dff60c1c3_0.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("right")
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("_zod")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l4587_7994107a22_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l4587_7994107a22_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l4587_7994107a22_103
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = "run"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_106, value_109)
                        _stmt_stack[-1].append(value_110)
                        local_t2p_l4588_4aedef70e9_110 = value_110
                        _roots.scopes[-1].append(local_t2p_l4588_4aedef70e9_110)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l4587_7994107a22_103
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = local_t2p_l4588_4aedef70e9_110
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_113, value_115)
                        _stmt_stack[-1].append(value_116)
                        local_t2p_l4589_b85da5720a_116 = value_116
                        _roots.scopes[-1].append(local_t2p_l4589_b85da5720a_116)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_118 = local_t2p_l4589_b85da5720a_116
                    value_119 = _Cell(value_118)
                    _stmt_stack[-1].append(value_119)
                    value_120 = local_t2p_l4587_7994107a22_103
                    value_121 = _Cell(value_120)
                    _stmt_stack[-1].append(value_121)
                    value_122 = local_t2p_l4588_4aedef70e9_110
                    value_123 = _Cell(value_122)
                    _stmt_stack[-1].append(value_123)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_124 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_124)
                                    local_t2p_l4590_ba3cdf08b9_124 = value_124
                                    _roots.scopes[-1].append(local_t2p_l4590_ba3cdf08b9_124)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_126 = local_t2p_l4590_ba3cdf08b9_124
                                    value_127 = _Cell(value_126)
                                    _stmt_stack[-1].append(value_127)
                                    value_128 = _Cell("value")
                                    _stmt_stack[-1].append(value_128)
                                    value_129 = local_t2p_l4577_d04a71739e_9
                                    value_130 = _Cell(value_129)
                                    _stmt_stack[-1].append(value_130)
                                    value_131 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = _Cell(value_131)
                                    _stmt_stack[-1].append(value_132)
                                    value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_127, value_128, value_132)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_134 = local_t2p_l4590_ba3cdf08b9_124
                                    value_135 = _Cell(value_134)
                                    _stmt_stack[-1].append(value_135)
                                    value_136 = _Cell("issues")
                                    _stmt_stack[-1].append(value_136)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_137 = _Vector([], 0)
                                            local_t2p_l4591_325e390f1e_137 = _roots.bind(_Cell(value_137))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_139 = _roots.keep(local_t2p_l4591_325e390f1e_137)
                                        value_140 = value_139
                                    value_141 = _Cell(value_140)
                                    _stmt_stack[-1].append(value_141)
                                    value_142 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_141)
                                    _stmt_stack[-1].append(value_142)
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_135, value_136, value_143)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_145 = local_t2p_l4590_ba3cdf08b9_124
                                value_146 = value_145
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = local_t2p_l4576_b7de41d094_5.get()
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = _roots.keep(_Vector([value_147, value_149], 2))
                            local_t2p_l4592_f32268a874_150 = _roots.bind(_Cell(value_150))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_152 = _roots.keep(local_t2p_l4592_f32268a874_150)
                        value_153 = value_152
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_119, value_121, value_123, value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = value_155
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_157)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_159 = local_t2p_l4580_6ed740489d_21
                value_160 = _Cell(value_159)
                _stmt_stack[-1].append(value_160)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_161 = local_t2p_l4578_cfcb481626_13.get()
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _Cell("Promise")
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(True)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_165, value_166)
                        _stmt_stack[-1].append(value_167)
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_164, value_168)
                        value_170 = value_169
                        value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_170,))
                        _stmt_stack[-1].append(value_171)
                        local_t2p_l4593_aa3f82c580_171 = value_171
                        _roots.scopes[-1].append(local_t2p_l4593_aa3f82c580_171)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_173 = local_t2p_l4593_aa3f82c580_171
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_174)
                    if value_175:
                        value_177 = local_t2p_l4593_aa3f82c580_171
                        value_176 = value_177
                    else:
                        value_178 = local_t2p_l4579_3b74ec5157_17.get()
                        _stmt_stack[-1].append(value_178)
                        value_179 = _Cell(value_178)
                        _stmt_stack[-1].append(value_179)
                        value_180 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell("Promise")
                        _stmt_stack[-1].append(value_182)
                        value_183 = _Cell(True)
                        _stmt_stack[-1].append(value_183)
                        value_184 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_182, value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell(value_184)
                        _stmt_stack[-1].append(value_185)
                        value_186 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_181, value_185)
                        value_187 = value_186
                        value_188 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_187,))
                        _stmt_stack[-1].append(value_188)
                        value_176 = value_188
                    value_189 = _roots.keep(value_176)
                value_190 = _Cell(value_189)
                _stmt_stack[-1].append(value_190)
                value_191 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_160, value_190)
            except (_Return, _Thrown) as _stmt_error:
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
                value_192 = local_t2p_l4580_6ed740489d_21
                value_193 = _Cell(value_192)
                _stmt_stack[-1].append(value_193)
                value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                _stmt_stack[-1].append(value_194)
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_195)
                if value_196:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_197 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_197)
                                        value_198 = _Cell(True)
                                        _stmt_stack[-1].append(value_198)
                                        value_199 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_197, value_198)
                                        _stmt_stack[-1].append(value_199)
                                        local_t2p_l4594_470c0bff0c_199 = value_199
                                        _roots.scopes[-1].append(local_t2p_l4594_470c0bff0c_199)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_201 = local_t2p_l4594_470c0bff0c_199
                                        value_202 = _Cell(value_201)
                                        _stmt_stack[-1].append(value_202)
                                        value_203 = "all"
                                        value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_203,))
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = _Cell(value_204)
                                        _stmt_stack[-1].append(value_205)
                                        value_206 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_202, value_205)
                                        _stmt_stack[-1].append(value_206)
                                        local_t2p_l4595_e7a146fe43_206 = value_206
                                        _roots.scopes[-1].append(local_t2p_l4595_e7a146fe43_206)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_208 = local_t2p_l4594_470c0bff0c_199
                                        value_209 = _Cell(value_208)
                                        _stmt_stack[-1].append(value_209)
                                        value_210 = local_t2p_l4595_e7a146fe43_206
                                        value_211 = _Cell(value_210)
                                        _stmt_stack[-1].append(value_211)
                                        value_212 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_209, value_211)
                                        _stmt_stack[-1].append(value_212)
                                        local_t2p_l4596_b1683302f7_212 = value_212
                                        _roots.scopes[-1].append(local_t2p_l4596_b1683302f7_212)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_214 = local_t2p_l4596_b1683302f7_212
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = local_t2p_l4594_470c0bff0c_199
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = local_t2p_l4595_e7a146fe43_206
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_220():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_221 = local_t2p_l4578_cfcb481626_13.get()
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = _Cell(value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell(value_223)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = local_t2p_l4579_3b74ec5157_17.get()
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = _Cell(value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = _Cell(value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = _roots.keep(_Vector([value_224, value_228], 2))
                                                        local_t2p_l4597_10519ea4b6_229 = _roots.bind(_Cell(value_229))
                                                    value_231 = _roots.keep(local_t2p_l4597_10519ea4b6_229)
                                                    value_232 = value_231
                                                return value_232
                                            value_233 = _roots.keep(value_220())
                                            value_234 = _Cell(value_233)
                                            _stmt_stack[-1].append(value_234)
                                            value_235 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = _Cell(value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _roots.keep(_Vector([value_236], 1))
                                            local_t2p_l4598_3e2bef91c6_237 = _roots.bind(_Cell(value_237))
                                        value_239 = _roots.keep(local_t2p_l4598_3e2bef91c6_237)
                                        value_240 = value_239
                                    value_241 = _Cell(value_240)
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_215, value_217, value_219, value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = value_242
                                local_t2p_l4599_259fbcd8ac_243 = value_243
                                _roots.scopes[-1].append(local_t2p_l4599_259fbcd8ac_243)
                            _stmt_stack.append([])
                            try:
                                value_245 = local_t2p_l4599_259fbcd8ac_243
                                value_246 = _Cell(value_245)
                                _stmt_stack[-1].append(value_246)
                                value_247 = "then"
                                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                                _stmt_stack[-1].append(value_248)
                                value_249 = _Cell(value_248)
                                _stmt_stack[-1].append(value_249)
                                value_250 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_246, value_249)
                                _stmt_stack[-1].append(value_250)
                                local_t2p_l4600_a1d067b384_250 = value_250
                                _roots.scopes[-1].append(local_t2p_l4600_a1d067b384_250)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_252 = local_t2p_l4599_259fbcd8ac_243
                                value_253 = _Cell(value_252)
                                _stmt_stack[-1].append(value_253)
                                value_254 = local_t2p_l4600_a1d067b384_250
                                value_255 = _Cell(value_254)
                                _stmt_stack[-1].append(value_255)
                                value_256 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_253, value_255)
                                _stmt_stack[-1].append(value_256)
                                local_t2p_l4601_6bf95b8773_256 = value_256
                                _roots.scopes[-1].append(local_t2p_l4601_6bf95b8773_256)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_258 = local_t2p_l4601_6bf95b8773_256
                            value_259 = _Cell(value_258)
                            _stmt_stack[-1].append(value_259)
                            value_260 = local_t2p_l4599_259fbcd8ac_243
                            value_261 = _Cell(value_260)
                            _stmt_stack[-1].append(value_261)
                            value_262 = local_t2p_l4600_a1d067b384_250
                            value_263 = _Cell(value_262)
                            _stmt_stack[-1].append(value_263)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_264 = _Cell("")
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell("([left, right]) => {\n                return handleIntersectionResults(payload, left, right);\n            }")
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell(False)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = _Cell(True)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = local_t2p_l4575_36995dc953_4.get()
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = _Cell(value_269)
                                    _stmt_stack[-1].append(value_270)
                                    def value_271(capture0):
                                        def invoke(argument1, argument2, argument3, argument4):
                                            return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_367e63894b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                        def clone():
                                            value_272 = capture0.get()
                                            value_273 = _storage._copy_e18b50ad06c684(value_272, True)
                                            value_274 = _Cell(value_273)
                                            return value_271(value_274)
                                        return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_367e63894b, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_367e63894b), (state, capture0,))
                                    value_275 = _roots.keep(value_271(value_270))
                                    value_276 = _Cell(value_275)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_264, value_265, value_266, value_267, value_268, value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell(value_277)
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = _roots.keep(_Vector([value_278], 1))
                                    local_t2p_l4602_29f46db191_279 = _roots.bind(_Cell(value_279))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_281 = _roots.keep(local_t2p_l4602_29f46db191_279)
                                value_282 = value_281
                            value_283 = _Cell(value_282)
                            _stmt_stack[-1].append(value_283)
                            value_284 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_259, value_261, value_263, value_283)
                            _stmt_stack[-1].append(value_284)
                            value_285 = value_284
                        _roots.operands[0].append(value_285)
                        return value_285
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_286 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:58915")
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell("handleIntersectionResults")
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(3.0)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell("function handleIntersectionResults(result, left, right) {\n    // Track which side(s) reject each key. A key rejection is reported only when BOTH sides reject it, so a key owned by one branch survives the other's key schema. strictObject reports these as unrecognized_keys; a record with an open key schema reports one invalid_key per key.\n    const unrecKeys = new Map();\n    let unrecIssue;\n    const keyIssues = new Map();\n    const collect = (iss, side) => {\n        let keys;\n        if (iss.code === \"unrecognized_keys\" && !iss.path?.length) {\n            unrecIssue ?? (unrecIssue = iss);\n            keys = iss.keys;\n        }\n        else if (iss.code === \"invalid_key\" && iss.origin === \"record\" && iss.path?.length === 1) {\n            const k = String(iss.path[0]);\n            if (!keyIssues.has(k))\n                keyIssues.set(k, iss);\n            keys = [k];\n        }\n        else {\n            return false;\n        }\n        for (const k of keys) {\n            if (!unrecKeys.has(k))\n                unrecKeys.set(k, {});\n            unrecKeys.get(k)[side] = true;\n        }\n        return true;\n    };\n    for (const iss of left.issues) {\n        if (!collect(iss, \"l\"))\n            result.issues.push(iss);\n    }\n    for (const iss of right.issues) {\n        if (!collect(iss, \"r\"))\n            result.issues.push(iss);\n    }\n    // Report only keys rejected by BOTH sides\n    const bothKeys = [...unrecKeys].filter(([, f]) => f.l && f.r).map(([k]) => k);\n    if (bothKeys.length) {\n        const aggregated = unrecIssue ? bothKeys.filter((k) => unrecIssue.keys.includes(k)) : [];\n        if (aggregated.length)\n            result.issues.push({ ...unrecIssue, keys: aggregated });\n        for (const k of bothKeys) {\n            if (!aggregated.includes(k) && keyIssues.has(k))\n                result.issues.push(keyIssues.get(k));\n        }\n    }\n    const merged = mergeValues(left.value, right.value);\n    if (!merged.valid) {\n        if (util.aborted(result))\n            return result;\n        throw new Error(`Unmergable intersection. Error path: ` + `${JSON.stringify(merged.mergeErrorPath)}`);\n    }\n    result.value = merged.data;\n    return result;\n}")
                _stmt_stack[-1].append(value_289)
                value_290 = _Cell(True)
                _stmt_stack[-1].append(value_290)
                value_291 = _Cell(True)
                _stmt_stack[-1].append(value_291)
                def value_292():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_162edce581(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_292()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_162edce581, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_162edce581), (state, ))
                value_293 = _roots.keep(value_292())
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_286, value_287, value_288, value_289, value_290, value_291, value_294)
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                value_297 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_299 = local_t2p_l4575_36995dc953_4.get()
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = local_t2p_l4578_cfcb481626_13.get()
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = local_t2p_l4579_3b74ec5157_17.get()
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = _Cell(value_307)
                        _stmt_stack[-1].append(value_308)
                        value_309 = _roots.keep(_Vector([value_300, value_304, value_308], 3))
                        local_t2p_l4603_0d4f88d3e9_309 = _roots.bind(_Cell(value_309))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_311 = _roots.keep(local_t2p_l4603_0d4f88d3e9_309)
                    value_312 = value_311
                value_313 = _Cell(value_312)
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell("handleIntersectionResults")
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(True)
                _stmt_stack[-1].append(value_315)
                value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_296, value_298, value_313, value_314, value_315)
                _stmt_stack[-1].append(value_316)
                _roots.operands[0].append(value_316)
                return value_316
            except (_Return, _Thrown) as _stmt_error:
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
                value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_317)
                return value_317
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6(state, local_t2p_l4634_eed80f1ca1_0, local_t2p_l4635_0931bbab39_1, local_t2p_l4636_50f65a2db1_2, local_t2p_l4637_8225cd3233_3, local_t2p_l4638_f18bc51377_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6 = True
    with state._heap.frame(state, (local_t2p_l4634_eed80f1ca1_0, local_t2p_l4635_0931bbab39_1, local_t2p_l4636_50f65a2db1_2, local_t2p_l4637_8225cd3233_3, local_t2p_l4638_f18bc51377_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4634_eed80f1ca1_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4638_f18bc51377_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4635_0931bbab39_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4636_50f65a2db1_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4638_f18bc51377_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_1275b7e301(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b4f5c14f23 = False
def fn____npm_cache_packages_e149b34141797f1bdf_b4f5c14f23(state, local_t2p_l4800_b9d8fc4742_0, local_t2p_l4801_7d2cc3fdf6_1, local_t2p_l4802_f77a654dd1_2, local_t2p_l4803_e105046bf8_3, local_t2p_l4804_ad0b912b7e_4, local_t2p_l4805_dccc0e8080_5, local_t2p_l4806_2bee23091e_6, local_t2p_l4807_1e3c2d6e07_7, local_t2p_l4808_4d03ff5f86_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b4f5c14f23"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4f5c14f23, unit_15117e683c2d, unit_232313f05355, unit_27fa1200fdb8, unit_31bab27ef392, unit_3d0c4d3b503e, unit_4232b63ffcb1, unit_4d89f1d7a209, unit_51fda80c043a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_af5bb352bec5, unit_b2f09dbb9d56, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4f5c14f23:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_0 as unit_15117e683c2d
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b4f5c14f23 = True
    with state._heap.frame(state, (local_t2p_l4800_b9d8fc4742_0, local_t2p_l4801_7d2cc3fdf6_1, local_t2p_l4802_f77a654dd1_2, local_t2p_l4803_e105046bf8_3, local_t2p_l4804_ad0b912b7e_4, local_t2p_l4805_dccc0e8080_5, local_t2p_l4806_2bee23091e_6, local_t2p_l4807_1e3c2d6e07_7, local_t2p_l4808_4d03ff5f86_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = _Cell("input")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l4809_ce2337ba59_12 = _roots.bind(_Cell(value_12))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_14 = _Cell("proms")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l4810_888f0ee412_16 = _roots.bind(_Cell(value_16))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_18 = _Cell("optinStart")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l4811_684bcc2aea_20 = _roots.bind(_Cell(value_20))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("optoutStart")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l4812_2db8a31342_24 = value_24
                _roots.scopes[-1].append(local_t2p_l4812_2db8a31342_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = _Cell("itemResults")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l4813_582b9bc6e8_28 = _roots.bind(_Cell(value_28))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("abortEarly")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l4814_bb22a7db52_32 = _roots.bind(_Cell(value_32))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = _Cell("itemAborted")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(True)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l4815_d4a7b79381_36 = _roots.bind(_Cell(value_36))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l4809_ce2337ba59_12.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = local_t2p_l4807_1e3c2d6e07_7.get()
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("value")
                _stmt_stack[-1].append(value_42)
                value_43 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_41, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_39, value_44)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_46 = _Cell("Array")
                        _stmt_stack[-1].append(value_46)
                        value_47 = _Cell(True)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_46, value_47)
                        _stmt_stack[-1].append(value_48)
                        local_t2p_l4816_ed7eff1347_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l4816_ed7eff1347_48)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_50 = local_t2p_l4816_ed7eff1347_48
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = "isArray"
                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_51, value_54)
                        _stmt_stack[-1].append(value_55)
                        local_t2p_l4817_3ae7236c15_55 = value_55
                        _roots.scopes[-1].append(local_t2p_l4817_3ae7236c15_55)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_57 = local_t2p_l4816_ed7eff1347_48
                        value_58 = _Cell(value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = local_t2p_l4817_3ae7236c15_55
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_58, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l4818_d0089798cf_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l4818_d0089798cf_61)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_63 = local_t2p_l4818_d0089798cf_61
                    value_64 = _Cell(value_63)
                    _stmt_stack[-1].append(value_64)
                    value_65 = local_t2p_l4816_ed7eff1347_48
                    value_66 = _Cell(value_65)
                    _stmt_stack[-1].append(value_66)
                    value_67 = local_t2p_l4817_3ae7236c15_55
                    value_68 = _Cell(value_67)
                    _stmt_stack[-1].append(value_68)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l4809_ce2337ba59_12.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_72], 1))
                            local_t2p_l4819_0d18f24284_73 = _roots.bind(_Cell(value_73))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l4819_0d18f24284_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_64, value_66, value_68, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_80)
                value_82 = not (value_81)
                value_83 = value_82
                value_84 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_83,))
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_85)
                if value_86:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_87 = local_t2p_l4807_1e3c2d6e07_7.get()
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell("issues")
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_88, value_89)
                                _stmt_stack[-1].append(value_90)
                                local_t2p_l4820_a1b6893c76_90 = value_90
                                _roots.scopes[-1].append(local_t2p_l4820_a1b6893c76_90)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l4820_a1b6893c76_90
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = "push"
                                value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                _stmt_stack[-1].append(value_95)
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_93, value_96)
                                _stmt_stack[-1].append(value_97)
                                local_t2p_l4821_157d6fdc7d_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l4821_157d6fdc7d_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_99 = local_t2p_l4820_a1b6893c76_90
                                value_100 = _Cell(value_99)
                                _stmt_stack[-1].append(value_100)
                                value_101 = local_t2p_l4821_157d6fdc7d_97
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_100, value_102)
                                _stmt_stack[-1].append(value_103)
                                local_t2p_l4822_ccf346cd21_103 = value_103
                                _roots.scopes[-1].append(local_t2p_l4822_ccf346cd21_103)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_105 = local_t2p_l4822_ccf346cd21_103
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l4820_a1b6893c76_90
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l4821_157d6fdc7d_97
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_111 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_111)
                                            local_t2p_l4823_be8a57f334_111 = value_111
                                            _roots.scopes[-1].append(local_t2p_l4823_be8a57f334_111)
                                        with _roots.heap.statement_context:
                                            value_113 = local_t2p_l4823_be8a57f334_111
                                            value_114 = _Cell(value_113)
                                            _stmt_stack[-1].append(value_114)
                                            value_115 = _Cell("input")
                                            _stmt_stack[-1].append(value_115)
                                            value_116 = local_t2p_l4809_ce2337ba59_12.get()
                                            _stmt_stack[-1].append(value_116)
                                            value_117 = _Cell(value_116)
                                            _stmt_stack[-1].append(value_117)
                                            value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                            _stmt_stack[-1].append(value_118)
                                            value_119 = _Cell(value_118)
                                            _stmt_stack[-1].append(value_119)
                                            value_120 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_114, value_115, value_119)
                                        with _roots.heap.statement_context:
                                            value_121 = local_t2p_l4823_be8a57f334_111
                                            value_122 = _Cell(value_121)
                                            _stmt_stack[-1].append(value_122)
                                            value_123 = _Cell("inst")
                                            _stmt_stack[-1].append(value_123)
                                            value_124 = local_t2p_l4800_b9d8fc4742_0.get()
                                            _stmt_stack[-1].append(value_124)
                                            value_125 = _Cell(value_124)
                                            _stmt_stack[-1].append(value_125)
                                            value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_122, value_123, value_125)
                                        with _roots.heap.statement_context:
                                            value_127 = local_t2p_l4823_be8a57f334_111
                                            value_128 = _Cell(value_127)
                                            _stmt_stack[-1].append(value_128)
                                            value_129 = _Cell("expected")
                                            _stmt_stack[-1].append(value_129)
                                            value_130 = "tuple"
                                            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                            _stmt_stack[-1].append(value_131)
                                            value_132 = _Cell(value_131)
                                            _stmt_stack[-1].append(value_132)
                                            value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_128, value_129, value_132)
                                        with _roots.heap.statement_context:
                                            value_134 = local_t2p_l4823_be8a57f334_111
                                            value_135 = _Cell(value_134)
                                            _stmt_stack[-1].append(value_135)
                                            value_136 = _Cell("code")
                                            _stmt_stack[-1].append(value_136)
                                            value_137 = "invalid_type"
                                            value_138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_137,))
                                            _stmt_stack[-1].append(value_138)
                                            value_139 = _Cell(value_138)
                                            _stmt_stack[-1].append(value_139)
                                            value_140 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_135, value_136, value_139)
                                        value_141 = local_t2p_l4823_be8a57f334_111
                                        value_142 = value_141
                                    value_143 = _Cell(value_142)
                                    _stmt_stack[-1].append(value_143)
                                    value_144 = _roots.keep(_Vector([value_143], 1))
                                    local_t2p_l4824_2a8a8acbe8_144 = _roots.bind(_Cell(value_144))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_146 = _roots.keep(local_t2p_l4824_2a8a8acbe8_144)
                                value_147 = value_146
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_106, value_108, value_110, value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = value_149
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_151 = local_t2p_l4807_1e3c2d6e07_7.get()
                        _stmt_stack[-1].append(value_151)
                        raise _Return(value_151)
                    except (_Return, _Thrown) as _stmt_error:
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
                    try:
                        value_152 = local_t2p_l4807_1e3c2d6e07_7.get()
                        local_t2p_l4825_d7a7043a36_152 = value_152
                        _roots.scopes[-1].append(local_t2p_l4825_d7a7043a36_152)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_154 = "value"
                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                        local_t2p_l4826_d87801554b_155 = value_155
                        _roots.scopes[-1].append(local_t2p_l4826_d87801554b_155)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        with _roots.heap.statement_context:
                            value_157 = local_t2p_l4803_e105046bf8_3.get()
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_158)
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_160)
                            if value_161:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_163 = local_t2p_l4803_e105046bf8_3.get()
                                        _stmt_stack[-1].append(value_163)
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_164)
                                        _stmt_stack[-1].append(value_165)
                                        local_t2p_l4827_bf2b5fda43_165 = value_165
                                        _roots.scopes[-1].append(local_t2p_l4827_bf2b5fda43_165)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_167 = local_t2p_l4827_bf2b5fda43_165
                                        value_168 = _Cell(value_167)
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = "alloc"
                                        value_170 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_169,))
                                        _stmt_stack[-1].append(value_170)
                                        value_171 = _Cell(value_170)
                                        _stmt_stack[-1].append(value_171)
                                        value_172 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_168, value_171)
                                        _stmt_stack[-1].append(value_172)
                                        local_t2p_l4828_6650087d2e_172 = value_172
                                        _roots.scopes[-1].append(local_t2p_l4828_6650087d2e_172)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_174 = local_t2p_l4827_bf2b5fda43_165
                                        value_175 = _Cell(value_174)
                                        _stmt_stack[-1].append(value_175)
                                        value_176 = local_t2p_l4828_6650087d2e_172
                                        value_177 = _Cell(value_176)
                                        _stmt_stack[-1].append(value_177)
                                        value_178 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_175, value_177)
                                        _stmt_stack[-1].append(value_178)
                                        local_t2p_l4829_b9b2a8a981_178 = value_178
                                        _roots.scopes[-1].append(local_t2p_l4829_b9b2a8a981_178)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_180 = local_t2p_l4829_b9b2a8a981_178
                                    value_181 = _Cell(value_180)
                                    _stmt_stack[-1].append(value_181)
                                    value_182 = local_t2p_l4827_bf2b5fda43_165
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = local_t2p_l4828_6650087d2e_172
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_186 = local_t2p_l4800_b9d8fc4742_0.get()
                                            _stmt_stack[-1].append(value_186)
                                            value_187 = _Cell(value_186)
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = local_t2p_l4807_1e3c2d6e07_7.get()
                                            _stmt_stack[-1].append(value_188)
                                            value_189 = _Cell(value_188)
                                            _stmt_stack[-1].append(value_189)
                                            def value_190():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_191 = _Vector([], 0)
                                                        local_t2p_l4830_8e0f9ef2d1_191 = _roots.bind(_Cell(value_191))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_193 = _roots.keep(local_t2p_l4830_8e0f9ef2d1_191)
                                                    value_194 = value_193
                                                return value_194
                                            value_195 = _roots.keep(value_190())
                                            value_196 = _Cell(value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_196)
                                            _stmt_stack[-1].append(value_197)
                                            value_198 = _Cell(value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = local_t2p_l4808_4d03ff5f86_8.get()
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = _Cell(value_199)
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = _roots.keep(_Vector([value_187, value_189, value_198, value_200], 4))
                                            local_t2p_l4831_9c60eab2ec_201 = _roots.bind(_Cell(value_201))
                                        value_203 = _roots.keep(local_t2p_l4831_9c60eab2ec_201)
                                        value_204 = value_203
                                    value_205 = _Cell(value_204)
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_181, value_183, value_185, value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = value_206
                                value_162 = value_207
                            else:
                                with _roots.heap.scope_context:
                                    try:
                                        value_208 = _Vector([], 0)
                                        local_t2p_l4832_c9a67d6f6c_208 = _roots.bind(_Cell(value_208))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_210 = _roots.keep(local_t2p_l4832_c9a67d6f6c_208)
                                    value_211 = value_210
                                value_212 = _Cell(value_211)
                                _stmt_stack[-1].append(value_212)
                                value_213 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_212)
                                _stmt_stack[-1].append(value_213)
                                value_162 = value_213
                            local_t2p_l4833_4a8c6cd359_213 = value_162
                            _roots.scopes[-1].append(local_t2p_l4833_4a8c6cd359_213)
                        _stmt_stack.append([])
                        try:
                            value_215 = local_t2p_l4825_d7a7043a36_152
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = local_t2p_l4826_d87801554b_155
                            value_218 = _Cell(value_217)
                            _stmt_stack[-1].append(value_218)
                            value_219 = local_t2p_l4833_4a8c6cd359_213
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            value_221 = _Cell(True)
                            _stmt_stack[-1].append(value_221)
                            value_222 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_216, value_218, value_220, value_221)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_223 = local_t2p_l4833_4a8c6cd359_213
                        value_224 = value_223
                    value_225 = _roots.keep(value_224)
            _stmt_stack.append([])
            try:
                value_226 = local_t2p_l4810_888f0ee412_16.get()
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(value_226)
                _stmt_stack[-1].append(value_227)
                with _roots.heap.scope_context:
                    try:
                        value_228 = _Vector([], 0)
                        local_t2p_l4834_ff776032d6_228 = _roots.bind(_Cell(value_228))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_230 = _roots.keep(local_t2p_l4834_ff776032d6_228)
                    value_231 = value_230
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                value_233 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_232)
                _stmt_stack[-1].append(value_233)
                value_234 = _Cell(value_233)
                _stmt_stack[-1].append(value_234)
                value_235 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_227, value_234)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_236 = local_t2p_l4811_684bcc2aea_20.get()
                _stmt_stack[-1].append(value_236)
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:64757")
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_239)
                value_240 = _Cell(2.0)
                _stmt_stack[-1].append(value_240)
                value_241 = _Cell("function getTupleOptStart(items, key) {\n    for (let i = items.length - 1; i >= 0; i--) {\n        // optin is a three-rung ladder so any rung above `undefined` permits an absent slot; optout stays two-valued.\n        const omittable = key === \"optin\" ? items[i]._zod.optin !== undefined : items[i]._zod.optout === \"optional\";\n        if (!omittable)\n            return i + 1;\n    }\n    return 0;\n}")
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(True)
                _stmt_stack[-1].append(value_242)
                value_243 = _Cell(True)
                _stmt_stack[-1].append(value_243)
                def value_244():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4bf4c77801(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_244()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4bf4c77801, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4bf4c77801), (state, ))
                value_245 = _roots.keep(value_244())
                value_246 = _Cell(value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_238, value_239, value_240, value_241, value_242, value_243, value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell(value_247)
                _stmt_stack[-1].append(value_248)
                value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_251 = local_t2p_l4802_f77a654dd1_2.get()
                        _stmt_stack[-1].append(value_251)
                        value_252 = _Cell(value_251)
                        _stmt_stack[-1].append(value_252)
                        value_253 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = "optin"
                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = _roots.keep(_Vector([value_254, value_257], 2))
                        local_t2p_l4835_afd83efffb_258 = _roots.bind(_Cell(value_258))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_260 = _roots.keep(local_t2p_l4835_afd83efffb_258)
                    value_261 = value_260
                value_262 = _Cell(value_261)
                _stmt_stack[-1].append(value_262)
                value_263 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_263)
                value_264 = _Cell(True)
                _stmt_stack[-1].append(value_264)
                value_265 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_248, value_250, value_262, value_263, value_264)
                _stmt_stack[-1].append(value_265)
                value_266 = _Cell(value_265)
                _stmt_stack[-1].append(value_266)
                value_267 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_237, value_266)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_268 = local_t2p_l4812_2db8a31342_24
                value_269 = _Cell(value_268)
                _stmt_stack[-1].append(value_269)
                value_270 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:64757")
                _stmt_stack[-1].append(value_270)
                value_271 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_271)
                value_272 = _Cell(2.0)
                _stmt_stack[-1].append(value_272)
                value_273 = _Cell("function getTupleOptStart(items, key) {\n    for (let i = items.length - 1; i >= 0; i--) {\n        // optin is a three-rung ladder so any rung above `undefined` permits an absent slot; optout stays two-valued.\n        const omittable = key === \"optin\" ? items[i]._zod.optin !== undefined : items[i]._zod.optout === \"optional\";\n        if (!omittable)\n            return i + 1;\n    }\n    return 0;\n}")
                _stmt_stack[-1].append(value_273)
                value_274 = _Cell(True)
                _stmt_stack[-1].append(value_274)
                value_275 = _Cell(True)
                _stmt_stack[-1].append(value_275)
                def value_276():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4bf4c77801(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_276()
                    return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4bf4c77801, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4bf4c77801), (state, ))
                value_277 = _roots.keep(value_276())
                value_278 = _Cell(value_277)
                _stmt_stack[-1].append(value_278)
                value_279 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_270, value_271, value_272, value_273, value_274, value_275, value_278)
                _stmt_stack[-1].append(value_279)
                value_280 = _Cell(value_279)
                _stmt_stack[-1].append(value_280)
                value_281 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_281)
                value_282 = _Cell(value_281)
                _stmt_stack[-1].append(value_282)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_283 = local_t2p_l4802_f77a654dd1_2.get()
                        _stmt_stack[-1].append(value_283)
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = "optout"
                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _roots.keep(_Vector([value_286, value_289], 2))
                        local_t2p_l4836_c15660cf55_290 = _roots.bind(_Cell(value_290))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_292 = _roots.keep(local_t2p_l4836_c15660cf55_290)
                    value_293 = value_292
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(True)
                _stmt_stack[-1].append(value_296)
                value_297 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_280, value_282, value_294, value_295, value_296)
                _stmt_stack[-1].append(value_297)
                value_298 = _Cell(value_297)
                _stmt_stack[-1].append(value_298)
                value_299 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_269, value_298)
            except (_Return, _Thrown) as _stmt_error:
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
                value_300 = local_t2p_l4801_7d2cc3fdf6_1.get()
                _stmt_stack[-1].append(value_300)
                value_301 = _Cell(value_300)
                _stmt_stack[-1].append(value_301)
                value_302 = _Cell("rest")
                _stmt_stack[-1].append(value_302)
                value_303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_301, value_302)
                _stmt_stack[-1].append(value_303)
                value_304 = _Cell(value_303)
                _stmt_stack[-1].append(value_304)
                value_305 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_304)
                value_306 = not (value_305)
                value_307 = value_306
                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_307,))
                _stmt_stack[-1].append(value_308)
                value_309 = _Cell(value_308)
                _stmt_stack[-1].append(value_309)
                value_310 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_309)
                if value_310:
                    with _roots.heap.statement_context:
                        value_311 = local_t2p_l4809_ce2337ba59_12.get()
                        _stmt_stack[-1].append(value_311)
                        value_312 = _Cell(value_311)
                        _stmt_stack[-1].append(value_312)
                        value_313 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = _Cell("length")
                        _stmt_stack[-1].append(value_315)
                        value_316 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_314, value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = local_t2p_l4811_684bcc2aea_20.get()
                        _stmt_stack[-1].append(value_318)
                        value_319 = _Cell(value_318)
                        _stmt_stack[-1].append(value_319)
                        value_320 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = _Cell("Lt")
                        _stmt_stack[-1].append(value_322)
                        value_323 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_317, value_321, value_322)
                        value_324 = value_323
                        value_325 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_324,))
                        _stmt_stack[-1].append(value_325)
                        value_326 = _Cell(value_325)
                        _stmt_stack[-1].append(value_326)
                        value_327 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_326)
                        if value_327:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_328 = local_t2p_l4807_1e3c2d6e07_7.get()
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = _Cell(value_328)
                                        _stmt_stack[-1].append(value_329)
                                        value_330 = _Cell("issues")
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_329, value_330)
                                        _stmt_stack[-1].append(value_331)
                                        local_t2p_l4837_bec3546bd0_331 = value_331
                                        _roots.scopes[-1].append(local_t2p_l4837_bec3546bd0_331)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_333 = local_t2p_l4837_bec3546bd0_331
                                        value_334 = _Cell(value_333)
                                        _stmt_stack[-1].append(value_334)
                                        value_335 = "push"
                                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = _Cell(value_336)
                                        _stmt_stack[-1].append(value_337)
                                        value_338 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_334, value_337)
                                        _stmt_stack[-1].append(value_338)
                                        local_t2p_l4838_90d2ce529d_338 = value_338
                                        _roots.scopes[-1].append(local_t2p_l4838_90d2ce529d_338)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_340 = local_t2p_l4837_bec3546bd0_331
                                        value_341 = _Cell(value_340)
                                        _stmt_stack[-1].append(value_341)
                                        value_342 = local_t2p_l4838_90d2ce529d_338
                                        value_343 = _Cell(value_342)
                                        _stmt_stack[-1].append(value_343)
                                        value_344 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_341, value_343)
                                        _stmt_stack[-1].append(value_344)
                                        local_t2p_l4839_e5e5aeb636_344 = value_344
                                        _roots.scopes[-1].append(local_t2p_l4839_e5e5aeb636_344)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_346 = local_t2p_l4839_e5e5aeb636_344
                                    value_347 = _Cell(value_346)
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = local_t2p_l4837_bec3546bd0_331
                                    value_349 = _Cell(value_348)
                                    _stmt_stack[-1].append(value_349)
                                    value_350 = local_t2p_l4838_90d2ce529d_338
                                    value_351 = _Cell(value_350)
                                    _stmt_stack[-1].append(value_351)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_352():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_353 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_353)
                                                        local_t2p_l4840_6ca013649a_353 = value_353
                                                        _roots.scopes[-1].append(local_t2p_l4840_6ca013649a_353)
                                                    with _roots.heap.statement_context:
                                                        value_355 = local_t2p_l4840_6ca013649a_353
                                                        value_356 = _Cell(value_355)
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = _Cell("code")
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = "too_small"
                                                        value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_358,))
                                                        _stmt_stack[-1].append(value_359)
                                                        value_360 = _Cell(value_359)
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_356, value_357, value_360)
                                                    with _roots.heap.statement_context:
                                                        value_362 = local_t2p_l4840_6ca013649a_353
                                                        value_363 = _Cell(value_362)
                                                        _stmt_stack[-1].append(value_363)
                                                        value_364 = _Cell("minimum")
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = local_t2p_l4811_684bcc2aea_20.get()
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_366)
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = _Cell(value_367)
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_363, value_364, value_368)
                                                    with _roots.heap.statement_context:
                                                        value_370 = local_t2p_l4840_6ca013649a_353
                                                        value_371 = _Cell(value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_372)
                                                        value_373 = True
                                                        value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_373,))
                                                        _stmt_stack[-1].append(value_374)
                                                        value_375 = _Cell(value_374)
                                                        _stmt_stack[-1].append(value_375)
                                                        value_376 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_371, value_372, value_375)
                                                    with _roots.heap.statement_context:
                                                        value_377 = local_t2p_l4840_6ca013649a_353
                                                        value_378 = _Cell(value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        value_379 = _Cell("input")
                                                        _stmt_stack[-1].append(value_379)
                                                        value_380 = local_t2p_l4809_ce2337ba59_12.get()
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = _Cell(value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = _Cell(value_382)
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_378, value_379, value_383)
                                                    with _roots.heap.statement_context:
                                                        value_385 = local_t2p_l4840_6ca013649a_353
                                                        value_386 = _Cell(value_385)
                                                        _stmt_stack[-1].append(value_386)
                                                        value_387 = _Cell("inst")
                                                        _stmt_stack[-1].append(value_387)
                                                        value_388 = local_t2p_l4800_b9d8fc4742_0.get()
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = _Cell(value_388)
                                                        _stmt_stack[-1].append(value_389)
                                                        value_390 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_386, value_387, value_389)
                                                    with _roots.heap.statement_context:
                                                        value_391 = local_t2p_l4840_6ca013649a_353
                                                        value_392 = _Cell(value_391)
                                                        _stmt_stack[-1].append(value_392)
                                                        value_393 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_393)
                                                        value_394 = "array"
                                                        value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                                                        _stmt_stack[-1].append(value_395)
                                                        value_396 = _Cell(value_395)
                                                        _stmt_stack[-1].append(value_396)
                                                        value_397 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_392, value_393, value_396)
                                                    value_398 = local_t2p_l4840_6ca013649a_353
                                                    value_399 = value_398
                                                return value_399
                                            value_400 = _roots.keep(value_352())
                                            value_401 = _Cell(value_400)
                                            _stmt_stack[-1].append(value_401)
                                            value_402 = _roots.keep(_Vector([value_401], 1))
                                            local_t2p_l4841_f243451070_402 = _roots.bind(_Cell(value_402))
                                        value_404 = _roots.keep(local_t2p_l4841_f243451070_402)
                                        value_405 = value_404
                                    value_406 = _Cell(value_405)
                                    _stmt_stack[-1].append(value_406)
                                    value_407 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_347, value_349, value_351, value_406)
                                    _stmt_stack[-1].append(value_407)
                                    value_408 = value_407
                            _stmt_stack.append([])
                            try:
                                value_409 = local_t2p_l4807_1e3c2d6e07_7.get()
                                _stmt_stack[-1].append(value_409)
                                raise _Return(value_409)
                            except (_Return, _Thrown) as _stmt_error:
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
                    with _roots.heap.statement_context:
                        value_410 = local_t2p_l4809_ce2337ba59_12.get()
                        _stmt_stack[-1].append(value_410)
                        value_411 = _Cell(value_410)
                        _stmt_stack[-1].append(value_411)
                        value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = _Cell("length")
                        _stmt_stack[-1].append(value_414)
                        value_415 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_413, value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = local_t2p_l4802_f77a654dd1_2.get()
                        _stmt_stack[-1].append(value_417)
                        value_418 = _Cell(value_417)
                        _stmt_stack[-1].append(value_418)
                        value_419 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = _Cell("length")
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_420, value_421)
                        _stmt_stack[-1].append(value_422)
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell("Gt")
                        _stmt_stack[-1].append(value_424)
                        value_425 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_416, value_423, value_424)
                        value_426 = value_425
                        value_427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_426,))
                        _stmt_stack[-1].append(value_427)
                        value_428 = _Cell(value_427)
                        _stmt_stack[-1].append(value_428)
                        value_429 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_428)
                        if value_429:
                            with _roots.heap.statement_context:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_430 = local_t2p_l4807_1e3c2d6e07_7.get()
                                        _stmt_stack[-1].append(value_430)
                                        value_431 = _Cell(value_430)
                                        _stmt_stack[-1].append(value_431)
                                        value_432 = _Cell("issues")
                                        _stmt_stack[-1].append(value_432)
                                        value_433 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_431, value_432)
                                        _stmt_stack[-1].append(value_433)
                                        local_t2p_l4842_5606ffa0d0_433 = value_433
                                        _roots.scopes[-1].append(local_t2p_l4842_5606ffa0d0_433)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_435 = local_t2p_l4842_5606ffa0d0_433
                                        value_436 = _Cell(value_435)
                                        _stmt_stack[-1].append(value_436)
                                        value_437 = "push"
                                        value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                                        _stmt_stack[-1].append(value_438)
                                        value_439 = _Cell(value_438)
                                        _stmt_stack[-1].append(value_439)
                                        value_440 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_436, value_439)
                                        _stmt_stack[-1].append(value_440)
                                        local_t2p_l4843_7c847da269_440 = value_440
                                        _roots.scopes[-1].append(local_t2p_l4843_7c847da269_440)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    _stmt_stack.append([])
                                    try:
                                        value_442 = local_t2p_l4842_5606ffa0d0_433
                                        value_443 = _Cell(value_442)
                                        _stmt_stack[-1].append(value_443)
                                        value_444 = local_t2p_l4843_7c847da269_440
                                        value_445 = _Cell(value_444)
                                        _stmt_stack[-1].append(value_445)
                                        value_446 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_443, value_445)
                                        _stmt_stack[-1].append(value_446)
                                        local_t2p_l4844_81ac21db89_446 = value_446
                                        _roots.scopes[-1].append(local_t2p_l4844_81ac21db89_446)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_448 = local_t2p_l4844_81ac21db89_446
                                    value_449 = _Cell(value_448)
                                    _stmt_stack[-1].append(value_449)
                                    value_450 = local_t2p_l4842_5606ffa0d0_433
                                    value_451 = _Cell(value_450)
                                    _stmt_stack[-1].append(value_451)
                                    value_452 = local_t2p_l4843_7c847da269_440
                                    value_453 = _Cell(value_452)
                                    _stmt_stack[-1].append(value_453)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            def value_454():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_455 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                        _stmt_stack[-1].append(value_455)
                                                        local_t2p_l4845_2f76b3e0b9_455 = value_455
                                                        _roots.scopes[-1].append(local_t2p_l4845_2f76b3e0b9_455)
                                                    with _roots.heap.statement_context:
                                                        value_457 = local_t2p_l4845_2f76b3e0b9_455
                                                        value_458 = _Cell(value_457)
                                                        _stmt_stack[-1].append(value_458)
                                                        value_459 = _Cell("code")
                                                        _stmt_stack[-1].append(value_459)
                                                        value_460 = "too_big"
                                                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                                                        _stmt_stack[-1].append(value_461)
                                                        value_462 = _Cell(value_461)
                                                        _stmt_stack[-1].append(value_462)
                                                        value_463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_458, value_459, value_462)
                                                    with _roots.heap.statement_context:
                                                        value_464 = local_t2p_l4845_2f76b3e0b9_455
                                                        value_465 = _Cell(value_464)
                                                        _stmt_stack[-1].append(value_465)
                                                        value_466 = _Cell("maximum")
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = local_t2p_l4802_f77a654dd1_2.get()
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = _Cell(value_467)
                                                        _stmt_stack[-1].append(value_468)
                                                        value_469 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_468)
                                                        _stmt_stack[-1].append(value_469)
                                                        value_470 = _Cell(value_469)
                                                        _stmt_stack[-1].append(value_470)
                                                        value_471 = _Cell("length")
                                                        _stmt_stack[-1].append(value_471)
                                                        value_472 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_470, value_471)
                                                        _stmt_stack[-1].append(value_472)
                                                        value_473 = _Cell(value_472)
                                                        _stmt_stack[-1].append(value_473)
                                                        value_474 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_465, value_466, value_473)
                                                    with _roots.heap.statement_context:
                                                        value_475 = local_t2p_l4845_2f76b3e0b9_455
                                                        value_476 = _Cell(value_475)
                                                        _stmt_stack[-1].append(value_476)
                                                        value_477 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_477)
                                                        value_478 = True
                                                        value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_478,))
                                                        _stmt_stack[-1].append(value_479)
                                                        value_480 = _Cell(value_479)
                                                        _stmt_stack[-1].append(value_480)
                                                        value_481 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_476, value_477, value_480)
                                                    with _roots.heap.statement_context:
                                                        value_482 = local_t2p_l4845_2f76b3e0b9_455
                                                        value_483 = _Cell(value_482)
                                                        _stmt_stack[-1].append(value_483)
                                                        value_484 = _Cell("input")
                                                        _stmt_stack[-1].append(value_484)
                                                        value_485 = local_t2p_l4809_ce2337ba59_12.get()
                                                        _stmt_stack[-1].append(value_485)
                                                        value_486 = _Cell(value_485)
                                                        _stmt_stack[-1].append(value_486)
                                                        value_487 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_486)
                                                        _stmt_stack[-1].append(value_487)
                                                        value_488 = _Cell(value_487)
                                                        _stmt_stack[-1].append(value_488)
                                                        value_489 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_483, value_484, value_488)
                                                    with _roots.heap.statement_context:
                                                        value_490 = local_t2p_l4845_2f76b3e0b9_455
                                                        value_491 = _Cell(value_490)
                                                        _stmt_stack[-1].append(value_491)
                                                        value_492 = _Cell("inst")
                                                        _stmt_stack[-1].append(value_492)
                                                        value_493 = local_t2p_l4800_b9d8fc4742_0.get()
                                                        _stmt_stack[-1].append(value_493)
                                                        value_494 = _Cell(value_493)
                                                        _stmt_stack[-1].append(value_494)
                                                        value_495 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_491, value_492, value_494)
                                                    with _roots.heap.statement_context:
                                                        value_496 = local_t2p_l4845_2f76b3e0b9_455
                                                        value_497 = _Cell(value_496)
                                                        _stmt_stack[-1].append(value_497)
                                                        value_498 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_498)
                                                        value_499 = "array"
                                                        value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_499,))
                                                        _stmt_stack[-1].append(value_500)
                                                        value_501 = _Cell(value_500)
                                                        _stmt_stack[-1].append(value_501)
                                                        value_502 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_497, value_498, value_501)
                                                    value_503 = local_t2p_l4845_2f76b3e0b9_455
                                                    value_504 = value_503
                                                return value_504
                                            value_505 = _roots.keep(value_454())
                                            value_506 = _Cell(value_505)
                                            _stmt_stack[-1].append(value_506)
                                            value_507 = _roots.keep(_Vector([value_506], 1))
                                            local_t2p_l4846_2eb75fbac4_507 = _roots.bind(_Cell(value_507))
                                        value_509 = _roots.keep(local_t2p_l4846_2eb75fbac4_507)
                                        value_510 = value_509
                                    value_511 = _Cell(value_510)
                                    _stmt_stack[-1].append(value_511)
                                    value_512 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_449, value_451, value_453, value_511)
                                    _stmt_stack[-1].append(value_512)
                                    value_513 = value_512
                        else:
                            pass
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_514 = local_t2p_l4813_582b9bc6e8_28.get()
                _stmt_stack[-1].append(value_514)
                value_515 = _Cell(value_514)
                _stmt_stack[-1].append(value_515)
                value_516 = _Cell("Array")
                _stmt_stack[-1].append(value_516)
                value_517 = _Cell(True)
                _stmt_stack[-1].append(value_517)
                value_518 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_516, value_517)
                _stmt_stack[-1].append(value_518)
                value_519 = _Cell(value_518)
                _stmt_stack[-1].append(value_519)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_520 = local_t2p_l4802_f77a654dd1_2.get()
                        _stmt_stack[-1].append(value_520)
                        value_521 = _Cell(value_520)
                        _stmt_stack[-1].append(value_521)
                        value_522 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_521)
                        _stmt_stack[-1].append(value_522)
                        value_523 = _Cell(value_522)
                        _stmt_stack[-1].append(value_523)
                        value_524 = _Cell("length")
                        _stmt_stack[-1].append(value_524)
                        value_525 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_523, value_524)
                        _stmt_stack[-1].append(value_525)
                        value_526 = _Cell(value_525)
                        _stmt_stack[-1].append(value_526)
                        value_527 = _roots.keep(_Vector([value_526], 1))
                        local_t2p_l4847_cc2a9b0733_527 = _roots.bind(_Cell(value_527))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_529 = _roots.keep(local_t2p_l4847_cc2a9b0733_527)
                    value_530 = value_529
                value_531 = _Cell(value_530)
                _stmt_stack[-1].append(value_531)
                value_532 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_519, value_531)
                _stmt_stack[-1].append(value_532)
                value_533 = _Cell(value_532)
                _stmt_stack[-1].append(value_533)
                value_534 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_515, value_533)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_535 = local_t2p_l4814_bb22a7db52_32.get()
                _stmt_stack[-1].append(value_535)
                value_536 = _Cell(value_535)
                _stmt_stack[-1].append(value_536)
                value_537 = local_t2p_l4801_7d2cc3fdf6_1.get()
                _stmt_stack[-1].append(value_537)
                value_538 = _Cell(value_537)
                _stmt_stack[-1].append(value_538)
                value_539 = _Cell("rest")
                _stmt_stack[-1].append(value_539)
                value_540 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_538, value_539)
                _stmt_stack[-1].append(value_540)
                value_541 = _Cell(value_540)
                _stmt_stack[-1].append(value_541)
                value_542 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_541)
                if value_542:
                    with _roots.heap.scope_context:
                        try:
                            value_544 = local_t2p_l4808_4d03ff5f86_8.get()
                            local_t2p_l4848_7e4efc549c_544 = value_544
                            _roots.scopes[-1].append(local_t2p_l4848_7e4efc549c_544)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_546 = local_t2p_l4848_7e4efc549c_544
                        value_547 = value_546.tag
                        value_548 = value_547 == 0
                        value_549 = value_548
                        if not value_548:
                            value_550 = local_t2p_l4848_7e4efc549c_544
                            value_551 = value_550.tag
                            value_552 = value_551 == 1
                            value_549 = value_552
                        if value_549:
                            value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_554)
                            value_553 = value_554
                        else:
                            value_555 = local_t2p_l4848_7e4efc549c_544
                            value_556 = _Cell(value_555)
                            _stmt_stack[-1].append(value_556)
                            value_557 = _Cell("abortEarly")
                            _stmt_stack[-1].append(value_557)
                            value_558 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_556, value_557)
                            _stmt_stack[-1].append(value_558)
                            value_553 = value_558
                        value_559 = _roots.keep(value_553)
                    value_543 = value_559
                else:
                    value_560 = _Cell("undefined")
                    _stmt_stack[-1].append(value_560)
                    value_561 = _Cell(True)
                    _stmt_stack[-1].append(value_561)
                    value_562 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_560, value_561)
                    _stmt_stack[-1].append(value_562)
                    value_543 = value_562
                value_563 = _Cell(value_543)
                _stmt_stack[-1].append(value_563)
                value_564 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_536, value_563)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_565 = local_t2p_l4815_d4a7b79381_36.get()
                _stmt_stack[-1].append(value_565)
                value_566 = _Cell(value_565)
                _stmt_stack[-1].append(value_566)
                value_567 = False
                value_568 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_567,))
                _stmt_stack[-1].append(value_568)
                value_569 = _Cell(value_568)
                _stmt_stack[-1].append(value_569)
                value_570 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_566, value_569)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_571 = _Cell("i")
                        _stmt_stack[-1].append(value_571)
                        value_572 = _Cell(True)
                        _stmt_stack[-1].append(value_572)
                        value_573 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_571, value_572)
                        _stmt_stack[-1].append(value_573)
                        local_t2p_l4849_a78f045438_573 = _roots.bind(_Cell(value_573))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_575 = local_t2p_l4849_a78f045438_573.get()
                        _stmt_stack[-1].append(value_575)
                        value_576 = _Cell(value_575)
                        _stmt_stack[-1].append(value_576)
                        value_577 = 0.0
                        value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_577,))
                        _stmt_stack[-1].append(value_578)
                        value_579 = _Cell(value_578)
                        _stmt_stack[-1].append(value_579)
                        value_580 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_576, value_579)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_581 = local_t2p_l4849_a78f045438_573.get()
                        _stmt_stack[-1].append(value_581)
                        value_582 = _Cell(value_581)
                        _stmt_stack[-1].append(value_582)
                        value_583 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_582)
                        _stmt_stack[-1].append(value_583)
                        local_t2p_l4849_a78f045438_573.value = value_583
                    except (_Return, _Thrown) as _stmt_error:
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
                            _stmt_stack.append([])
                            try:
                                value_584 = local_t2p_l4849_a78f045438_573.get()
                                _stmt_stack[-1].append(value_584)
                                value_585 = _Cell(value_584)
                                _stmt_stack[-1].append(value_585)
                                value_586 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_585)
                                _stmt_stack[-1].append(value_586)
                                value_587 = _Cell(value_586)
                                _stmt_stack[-1].append(value_587)
                                value_588 = local_t2p_l4802_f77a654dd1_2.get()
                                _stmt_stack[-1].append(value_588)
                                value_589 = _Cell(value_588)
                                _stmt_stack[-1].append(value_589)
                                value_590 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_589)
                                _stmt_stack[-1].append(value_590)
                                value_591 = _Cell(value_590)
                                _stmt_stack[-1].append(value_591)
                                value_592 = _Cell("length")
                                _stmt_stack[-1].append(value_592)
                                value_593 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_591, value_592)
                                _stmt_stack[-1].append(value_593)
                                value_594 = _Cell(value_593)
                                _stmt_stack[-1].append(value_594)
                                value_595 = _Cell("Lt")
                                _stmt_stack[-1].append(value_595)
                                value_596 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_587, value_594, value_595)
                                value_597 = value_596
                                value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_597,))
                                _stmt_stack[-1].append(value_598)
                                value_599 = _Cell(value_598)
                                _stmt_stack[-1].append(value_599)
                                value_600 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_599)
                                value_601 = value_600
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_601:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_602 = _Cell("r")
                                        _stmt_stack[-1].append(value_602)
                                        value_603 = _Cell(False)
                                        _stmt_stack[-1].append(value_603)
                                        value_604 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_602, value_603)
                                        _stmt_stack[-1].append(value_604)
                                        local_t2p_l4850_0f001422af_604 = _roots.bind(_Cell(value_604))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_606 = local_t2p_l4850_0f001422af_604.get()
                                        _stmt_stack[-1].append(value_606)
                                        value_607 = _Cell(value_606)
                                        _stmt_stack[-1].append(value_607)
                                        def value_608():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_609 = local_t2p_l4802_f77a654dd1_2.get()
                                                    _stmt_stack[-1].append(value_609)
                                                    value_610 = _Cell(value_609)
                                                    _stmt_stack[-1].append(value_610)
                                                    value_611 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_610)
                                                    _stmt_stack[-1].append(value_611)
                                                    value_612 = _Cell(value_611)
                                                    _stmt_stack[-1].append(value_612)
                                                    value_613 = local_t2p_l4849_a78f045438_573.get()
                                                    _stmt_stack[-1].append(value_613)
                                                    value_614 = _Cell(value_613)
                                                    _stmt_stack[-1].append(value_614)
                                                    value_615 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_614)
                                                    _stmt_stack[-1].append(value_615)
                                                    value_616 = _Cell(value_615)
                                                    _stmt_stack[-1].append(value_616)
                                                    value_617 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_612, value_616)
                                                    _stmt_stack[-1].append(value_617)
                                                    value_618 = _Cell(value_617)
                                                    _stmt_stack[-1].append(value_618)
                                                    value_619 = _Cell("_zod")
                                                    _stmt_stack[-1].append(value_619)
                                                    value_620 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_618, value_619)
                                                    _stmt_stack[-1].append(value_620)
                                                    local_t2p_l4851_36d0339de4_620 = value_620
                                                    _roots.scopes[-1].append(local_t2p_l4851_36d0339de4_620)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_622 = local_t2p_l4851_36d0339de4_620
                                                    value_623 = _Cell(value_622)
                                                    _stmt_stack[-1].append(value_623)
                                                    value_624 = "run"
                                                    value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_624,))
                                                    _stmt_stack[-1].append(value_625)
                                                    value_626 = _Cell(value_625)
                                                    _stmt_stack[-1].append(value_626)
                                                    value_627 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_623, value_626)
                                                    _stmt_stack[-1].append(value_627)
                                                    local_t2p_l4852_b57aaf2bfe_627 = value_627
                                                    _roots.scopes[-1].append(local_t2p_l4852_b57aaf2bfe_627)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                _stmt_stack.append([])
                                                try:
                                                    value_629 = local_t2p_l4851_36d0339de4_620
                                                    value_630 = _Cell(value_629)
                                                    _stmt_stack[-1].append(value_630)
                                                    value_631 = local_t2p_l4852_b57aaf2bfe_627
                                                    value_632 = _Cell(value_631)
                                                    _stmt_stack[-1].append(value_632)
                                                    value_633 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_630, value_632)
                                                    _stmt_stack[-1].append(value_633)
                                                    local_t2p_l4853_e163f13481_633 = value_633
                                                    _roots.scopes[-1].append(local_t2p_l4853_e163f13481_633)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_635 = local_t2p_l4853_e163f13481_633
                                                value_636 = _Cell(value_635)
                                                _stmt_stack[-1].append(value_636)
                                                value_637 = local_t2p_l4851_36d0339de4_620
                                                value_638 = _Cell(value_637)
                                                _stmt_stack[-1].append(value_638)
                                                value_639 = local_t2p_l4852_b57aaf2bfe_627
                                                value_640 = _Cell(value_639)
                                                _stmt_stack[-1].append(value_640)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_641 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                _stmt_stack[-1].append(value_641)
                                                                local_t2p_l4854_e1d866f080_641 = value_641
                                                                _roots.scopes[-1].append(local_t2p_l4854_e1d866f080_641)
                                                            with _roots.heap.statement_context:
                                                                value_643 = local_t2p_l4854_e1d866f080_641
                                                                value_644 = _Cell(value_643)
                                                                _stmt_stack[-1].append(value_644)
                                                                value_645 = _Cell("value")
                                                                _stmt_stack[-1].append(value_645)
                                                                value_646 = local_t2p_l4809_ce2337ba59_12.get()
                                                                _stmt_stack[-1].append(value_646)
                                                                value_647 = _Cell(value_646)
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                value_649 = _Cell(value_648)
                                                                _stmt_stack[-1].append(value_649)
                                                                value_650 = local_t2p_l4849_a78f045438_573.get()
                                                                _stmt_stack[-1].append(value_650)
                                                                value_651 = _Cell(value_650)
                                                                _stmt_stack[-1].append(value_651)
                                                                value_652 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_651)
                                                                _stmt_stack[-1].append(value_652)
                                                                value_653 = _Cell(value_652)
                                                                _stmt_stack[-1].append(value_653)
                                                                value_654 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_649, value_653)
                                                                _stmt_stack[-1].append(value_654)
                                                                value_655 = _Cell(value_654)
                                                                _stmt_stack[-1].append(value_655)
                                                                value_656 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_644, value_645, value_655)
                                                            with _roots.heap.statement_context:
                                                                value_657 = local_t2p_l4854_e1d866f080_641
                                                                value_658 = _Cell(value_657)
                                                                _stmt_stack[-1].append(value_658)
                                                                value_659 = _Cell("issues")
                                                                _stmt_stack[-1].append(value_659)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_660 = _Vector([], 0)
                                                                        local_t2p_l4855_25cada338f_660 = _roots.bind(_Cell(value_660))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_662 = _roots.keep(local_t2p_l4855_25cada338f_660)
                                                                    value_663 = value_662
                                                                value_664 = _Cell(value_663)
                                                                _stmt_stack[-1].append(value_664)
                                                                value_665 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_664)
                                                                _stmt_stack[-1].append(value_665)
                                                                value_666 = _Cell(value_665)
                                                                _stmt_stack[-1].append(value_666)
                                                                value_667 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_658, value_659, value_666)
                                                            value_668 = local_t2p_l4854_e1d866f080_641
                                                            value_669 = value_668
                                                        value_670 = _Cell(value_669)
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = local_t2p_l4808_4d03ff5f86_8.get()
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = _Cell(value_671)
                                                        _stmt_stack[-1].append(value_672)
                                                        value_673 = _roots.keep(_Vector([value_670, value_672], 2))
                                                        local_t2p_l4856_af654778d0_673 = _roots.bind(_Cell(value_673))
                                                    value_675 = _roots.keep(local_t2p_l4856_af654778d0_673)
                                                    value_676 = value_675
                                                value_677 = _Cell(value_676)
                                                _stmt_stack[-1].append(value_677)
                                                value_678 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_636, value_638, value_640, value_677)
                                                _stmt_stack[-1].append(value_678)
                                                value_679 = value_678
                                            return value_679
                                        value_680 = _roots.keep(value_608())
                                        value_681 = _Cell(value_680)
                                        _stmt_stack[-1].append(value_681)
                                        value_682 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_607, value_681)
                                    with _roots.heap.statement_context:
                                        value_683 = local_t2p_l4850_0f001422af_604.get()
                                        _stmt_stack[-1].append(value_683)
                                        value_684 = _Cell(value_683)
                                        _stmt_stack[-1].append(value_684)
                                        value_685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_684)
                                        _stmt_stack[-1].append(value_685)
                                        value_686 = _Cell(value_685)
                                        _stmt_stack[-1].append(value_686)
                                        value_687 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_687)
                                        value_688 = _Cell(True)
                                        _stmt_stack[-1].append(value_688)
                                        value_689 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_687, value_688)
                                        _stmt_stack[-1].append(value_689)
                                        value_690 = _Cell(value_689)
                                        _stmt_stack[-1].append(value_690)
                                        value_691 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_686, value_690)
                                        value_692 = value_691
                                        value_693 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_692,))
                                        _stmt_stack[-1].append(value_693)
                                        value_694 = _Cell(value_693)
                                        _stmt_stack[-1].append(value_694)
                                        value_695 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_694)
                                        if value_695:
                                            def value_696():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_697 = local_t2p_l4810_888f0ee412_16.get()
                                                            _stmt_stack[-1].append(value_697)
                                                            value_698 = _Cell(value_697)
                                                            _stmt_stack[-1].append(value_698)
                                                            value_699 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_698)
                                                            _stmt_stack[-1].append(value_699)
                                                            local_t2p_l4857_97918779c9_699 = value_699
                                                            _roots.scopes[-1].append(local_t2p_l4857_97918779c9_699)
                                                        with _roots.heap.statement_context:
                                                            value_701 = local_t2p_l4857_97918779c9_699
                                                            value_702 = _Cell(value_701)
                                                            _stmt_stack[-1].append(value_702)
                                                            value_703 = "push"
                                                            value_704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_703,))
                                                            _stmt_stack[-1].append(value_704)
                                                            value_705 = _Cell(value_704)
                                                            _stmt_stack[-1].append(value_705)
                                                            value_706 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_702, value_705)
                                                            _stmt_stack[-1].append(value_706)
                                                            local_t2p_l4858_100dc5fad7_706 = value_706
                                                            _roots.scopes[-1].append(local_t2p_l4858_100dc5fad7_706)
                                                        with _roots.heap.statement_context:
                                                            value_708 = local_t2p_l4857_97918779c9_699
                                                            value_709 = _Cell(value_708)
                                                            _stmt_stack[-1].append(value_709)
                                                            value_710 = local_t2p_l4858_100dc5fad7_706
                                                            value_711 = _Cell(value_710)
                                                            _stmt_stack[-1].append(value_711)
                                                            value_712 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_709, value_711)
                                                            _stmt_stack[-1].append(value_712)
                                                            local_t2p_l4859_e5344d7d4f_712 = value_712
                                                            _roots.scopes[-1].append(local_t2p_l4859_e5344d7d4f_712)
                                                        value_714 = local_t2p_l4859_e5344d7d4f_712
                                                        value_715 = _Cell(value_714)
                                                        _stmt_stack[-1].append(value_715)
                                                        value_716 = local_t2p_l4857_97918779c9_699
                                                        value_717 = _Cell(value_716)
                                                        _stmt_stack[-1].append(value_717)
                                                        value_718 = local_t2p_l4858_100dc5fad7_706
                                                        value_719 = _Cell(value_718)
                                                        _stmt_stack[-1].append(value_719)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_720 = local_t2p_l4850_0f001422af_604.get()
                                                                        _stmt_stack[-1].append(value_720)
                                                                        value_721 = _Cell(value_720)
                                                                        _stmt_stack[-1].append(value_721)
                                                                        value_722 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_721)
                                                                        _stmt_stack[-1].append(value_722)
                                                                        local_t2p_l4860_678ff4e498_722 = value_722
                                                                        _roots.scopes[-1].append(local_t2p_l4860_678ff4e498_722)
                                                                    with _roots.heap.statement_context:
                                                                        value_724 = local_t2p_l4860_678ff4e498_722
                                                                        value_725 = _Cell(value_724)
                                                                        _stmt_stack[-1].append(value_725)
                                                                        value_726 = "then"
                                                                        value_727 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_726,))
                                                                        _stmt_stack[-1].append(value_727)
                                                                        value_728 = _Cell(value_727)
                                                                        _stmt_stack[-1].append(value_728)
                                                                        value_729 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_725, value_728)
                                                                        _stmt_stack[-1].append(value_729)
                                                                        local_t2p_l4861_52fdc0f8e6_729 = value_729
                                                                        _roots.scopes[-1].append(local_t2p_l4861_52fdc0f8e6_729)
                                                                    with _roots.heap.statement_context:
                                                                        value_731 = local_t2p_l4860_678ff4e498_722
                                                                        value_732 = _Cell(value_731)
                                                                        _stmt_stack[-1].append(value_732)
                                                                        value_733 = local_t2p_l4861_52fdc0f8e6_729
                                                                        value_734 = _Cell(value_733)
                                                                        _stmt_stack[-1].append(value_734)
                                                                        value_735 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_732, value_734)
                                                                        _stmt_stack[-1].append(value_735)
                                                                        local_t2p_l4862_e63fd2945e_735 = value_735
                                                                        _roots.scopes[-1].append(local_t2p_l4862_e63fd2945e_735)
                                                                    value_737 = local_t2p_l4862_e63fd2945e_735
                                                                    value_738 = _Cell(value_737)
                                                                    _stmt_stack[-1].append(value_738)
                                                                    value_739 = local_t2p_l4860_678ff4e498_722
                                                                    value_740 = _Cell(value_739)
                                                                    _stmt_stack[-1].append(value_740)
                                                                    value_741 = local_t2p_l4861_52fdc0f8e6_729
                                                                    value_742 = _Cell(value_741)
                                                                    _stmt_stack[-1].append(value_742)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_743 = _Cell("")
                                                                            _stmt_stack[-1].append(value_743)
                                                                            value_744 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_744)
                                                                            value_745 = _Cell("(rr) => {\n                    itemResults[i] = rr;\n                }")
                                                                            _stmt_stack[-1].append(value_745)
                                                                            value_746 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_746)
                                                                            value_747 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_747)
                                                                            value_748 = local_t2p_l4813_582b9bc6e8_28.get()
                                                                            _stmt_stack[-1].append(value_748)
                                                                            value_749 = _Cell(value_748)
                                                                            _stmt_stack[-1].append(value_749)
                                                                            value_750 = local_t2p_l4849_a78f045438_573.get()
                                                                            _stmt_stack[-1].append(value_750)
                                                                            value_751 = _Cell(value_750)
                                                                            _stmt_stack[-1].append(value_751)
                                                                            def value_752(capture0, capture1):
                                                                                def invoke(argument2, argument3, argument4, argument5):
                                                                                    return unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                def clone():
                                                                                    value_753 = capture0.get()
                                                                                    value_754 = _Cell(value_753)
                                                                                    value_755 = capture1.get()
                                                                                    value_756 = _Cell(value_755)
                                                                                    return value_752(value_754, value_756)
                                                                                return _Function(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe, invoke, clone, state._function_code(unit_15117e683c2d.fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe), (state, capture0, capture1,))
                                                                            value_757 = _roots.keep(value_752(value_749, value_751))
                                                                            value_758 = _Cell(value_757)
                                                                            _stmt_stack[-1].append(value_758)
                                                                            value_759 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_743, value_744, value_745, value_746, value_747, value_758)
                                                                            _stmt_stack[-1].append(value_759)
                                                                            value_760 = _Cell(value_759)
                                                                            _stmt_stack[-1].append(value_760)
                                                                            value_761 = _roots.keep(_Vector([value_760], 1))
                                                                            local_t2p_l4863_d0a4e54939_761 = _roots.bind(_Cell(value_761))
                                                                        value_763 = _roots.keep(local_t2p_l4863_d0a4e54939_761)
                                                                        value_764 = value_763
                                                                    value_765 = _Cell(value_764)
                                                                    _stmt_stack[-1].append(value_765)
                                                                    value_766 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_738, value_740, value_742, value_765)
                                                                    _stmt_stack[-1].append(value_766)
                                                                    value_767 = value_766
                                                                value_768 = _Cell(value_767)
                                                                _stmt_stack[-1].append(value_768)
                                                                value_769 = _roots.keep(_Vector([value_768], 1))
                                                                local_t2p_l4864_0bfcdc99e0_769 = _roots.bind(_Cell(value_769))
                                                            value_771 = _roots.keep(local_t2p_l4864_0bfcdc99e0_769)
                                                            value_772 = value_771
                                                        value_773 = _Cell(value_772)
                                                        _stmt_stack[-1].append(value_773)
                                                        value_774 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_715, value_717, value_719, value_773)
                                                        _stmt_stack[-1].append(value_774)
                                                        value_775 = value_774
                                            value_696()
                                        else:
                                            def value_776():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_777 = local_t2p_l4813_582b9bc6e8_28.get()
                                                            _stmt_stack[-1].append(value_777)
                                                            value_778 = _Cell(value_777)
                                                            _stmt_stack[-1].append(value_778)
                                                            value_779 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_778)
                                                            _stmt_stack[-1].append(value_779)
                                                            local_t2p_l4865_16bfa0e58b_779 = value_779
                                                            _roots.scopes[-1].append(local_t2p_l4865_16bfa0e58b_779)
                                                        with _roots.heap.statement_context:
                                                            value_781 = local_t2p_l4849_a78f045438_573.get()
                                                            _stmt_stack[-1].append(value_781)
                                                            value_782 = _Cell(value_781)
                                                            _stmt_stack[-1].append(value_782)
                                                            value_783 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_782)
                                                            _stmt_stack[-1].append(value_783)
                                                            local_t2p_l4866_f6f4008794_783 = value_783
                                                            _roots.scopes[-1].append(local_t2p_l4866_f6f4008794_783)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_785 = local_t2p_l4850_0f001422af_604.get()
                                                                _stmt_stack[-1].append(value_785)
                                                                value_786 = _Cell(value_785)
                                                                _stmt_stack[-1].append(value_786)
                                                                value_787 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_786)
                                                                _stmt_stack[-1].append(value_787)
                                                                local_t2p_l4867_a8234e1415_787 = value_787
                                                                _roots.scopes[-1].append(local_t2p_l4867_a8234e1415_787)
                                                            with _roots.heap.statement_context:
                                                                value_789 = local_t2p_l4865_16bfa0e58b_779
                                                                value_790 = _Cell(value_789)
                                                                _stmt_stack[-1].append(value_790)
                                                                value_791 = local_t2p_l4866_f6f4008794_783
                                                                value_792 = _Cell(value_791)
                                                                _stmt_stack[-1].append(value_792)
                                                                value_793 = local_t2p_l4867_a8234e1415_787
                                                                value_794 = _Cell(value_793)
                                                                _stmt_stack[-1].append(value_794)
                                                                value_795 = _Cell(True)
                                                                _stmt_stack[-1].append(value_795)
                                                                value_796 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_790, value_792, value_794, value_795)
                                                            value_797 = local_t2p_l4867_a8234e1415_787
                                                            value_798 = value_797
                                                        value_799 = _roots.keep(value_798)
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_800 = local_t2p_l4814_bb22a7db52_32.get()
                                                            _stmt_stack[-1].append(value_800)
                                                            value_801 = _Cell(value_800)
                                                            _stmt_stack[-1].append(value_801)
                                                            value_802 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_801)
                                                            _stmt_stack[-1].append(value_802)
                                                            local_t2p_l4868_19e87d6904_802 = _roots.bind(_Cell(value_802))
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                try:
                                                                    value_804 = True
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                if not value_804:
                                                                    break
                                                                try:
                                                                    with _roots.heap.statement_context:
                                                                        value_805 = local_t2p_l4868_19e87d6904_802.get()
                                                                        _stmt_stack[-1].append(value_805)
                                                                        value_806 = _Cell(value_805)
                                                                        _stmt_stack[-1].append(value_806)
                                                                        value_807 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_806)
                                                                        if value_807:
                                                                            with _roots.heap.statement_context:
                                                                                value_808 = local_t2p_l4815_d4a7b79381_36.get()
                                                                                _stmt_stack[-1].append(value_808)
                                                                                value_809 = _Cell(value_808)
                                                                                _stmt_stack[-1].append(value_809)
                                                                                value_810 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_809)
                                                                                _stmt_stack[-1].append(value_810)
                                                                                value_811 = _Cell(value_810)
                                                                                _stmt_stack[-1].append(value_811)
                                                                                value_812 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_811)
                                                                                value_813 = not (value_812)
                                                                                value_814 = value_813
                                                                                value_815 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_814,))
                                                                                _stmt_stack[-1].append(value_815)
                                                                                local_t2p_l4868_19e87d6904_802.value = value_815
                                                                        else:
                                                                            with _roots.heap.statement_context:
                                                                                raise _Break()
                                                                    with _roots.heap.statement_context:
                                                                        value_816 = local_t2p_l4868_19e87d6904_802.get()
                                                                        _stmt_stack[-1].append(value_816)
                                                                        value_817 = _Cell(value_816)
                                                                        _stmt_stack[-1].append(value_817)
                                                                        value_818 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_817)
                                                                        if value_818:
                                                                            with _roots.heap.statement_context:
                                                                                value_819 = local_t2p_l4850_0f001422af_604.get()
                                                                                _stmt_stack[-1].append(value_819)
                                                                                value_820 = _Cell(value_819)
                                                                                _stmt_stack[-1].append(value_820)
                                                                                value_821 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_820)
                                                                                _stmt_stack[-1].append(value_821)
                                                                                value_822 = _Cell(value_821)
                                                                                _stmt_stack[-1].append(value_822)
                                                                                value_823 = _Cell("issues")
                                                                                _stmt_stack[-1].append(value_823)
                                                                                value_824 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_822, value_823)
                                                                                _stmt_stack[-1].append(value_824)
                                                                                value_825 = _Cell(value_824)
                                                                                _stmt_stack[-1].append(value_825)
                                                                                value_826 = _Cell("length")
                                                                                _stmt_stack[-1].append(value_826)
                                                                                value_827 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_825, value_826)
                                                                                _stmt_stack[-1].append(value_827)
                                                                                local_t2p_l4868_19e87d6904_802.value = value_827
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
                                                        value_828 = local_t2p_l4868_19e87d6904_802.get()
                                                        _stmt_stack[-1].append(value_828)
                                                        value_829 = value_828
                                                    value_830 = _Cell(value_829)
                                                    _stmt_stack[-1].append(value_830)
                                                    value_831 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_830)
                                                    if value_831:
                                                        with _roots.heap.statement_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_832 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                _stmt_stack[-1].append(value_832)
                                                                                value_833 = _Cell(value_832)
                                                                                _stmt_stack[-1].append(value_833)
                                                                                value_834 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_833)
                                                                                _stmt_stack[-1].append(value_834)
                                                                                local_t2p_l4869_6e136328de_834 = value_834
                                                                                _roots.scopes[-1].append(local_t2p_l4869_6e136328de_834)
                                                                            with _roots.heap.statement_context:
                                                                                value_836 = local_t2p_l4869_6e136328de_834
                                                                                value_837 = _Cell(value_836)
                                                                                _stmt_stack[-1].append(value_837)
                                                                                value_838 = "aborted"
                                                                                value_839 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_838,))
                                                                                _stmt_stack[-1].append(value_839)
                                                                                value_840 = _Cell(value_839)
                                                                                _stmt_stack[-1].append(value_840)
                                                                                value_841 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_837, value_840)
                                                                                _stmt_stack[-1].append(value_841)
                                                                                local_t2p_l4870_84406d2e43_841 = value_841
                                                                                _roots.scopes[-1].append(local_t2p_l4870_84406d2e43_841)
                                                                            with _roots.heap.statement_context:
                                                                                value_843 = local_t2p_l4869_6e136328de_834
                                                                                value_844 = _Cell(value_843)
                                                                                _stmt_stack[-1].append(value_844)
                                                                                value_845 = local_t2p_l4870_84406d2e43_841
                                                                                value_846 = _Cell(value_845)
                                                                                _stmt_stack[-1].append(value_846)
                                                                                value_847 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_844, value_846)
                                                                                _stmt_stack[-1].append(value_847)
                                                                                local_t2p_l4871_f5fbb0fa9c_847 = value_847
                                                                                _roots.scopes[-1].append(local_t2p_l4871_f5fbb0fa9c_847)
                                                                            value_849 = local_t2p_l4871_f5fbb0fa9c_847
                                                                            value_850 = _Cell(value_849)
                                                                            _stmt_stack[-1].append(value_850)
                                                                            value_851 = local_t2p_l4869_6e136328de_834
                                                                            value_852 = _Cell(value_851)
                                                                            _stmt_stack[-1].append(value_852)
                                                                            value_853 = local_t2p_l4870_84406d2e43_841
                                                                            value_854 = _Cell(value_853)
                                                                            _stmt_stack[-1].append(value_854)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_855 = local_t2p_l4850_0f001422af_604.get()
                                                                                    _stmt_stack[-1].append(value_855)
                                                                                    value_856 = _Cell(value_855)
                                                                                    _stmt_stack[-1].append(value_856)
                                                                                    value_857 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_856)
                                                                                    _stmt_stack[-1].append(value_857)
                                                                                    value_858 = _Cell(value_857)
                                                                                    _stmt_stack[-1].append(value_858)
                                                                                    value_859 = _roots.keep(_Vector([value_858], 1))
                                                                                    local_t2p_l4872_d5c9bf09f1_859 = _roots.bind(_Cell(value_859))
                                                                                value_861 = _roots.keep(local_t2p_l4872_d5c9bf09f1_859)
                                                                                value_862 = value_861
                                                                            value_863 = _Cell(value_862)
                                                                            _stmt_stack[-1].append(value_863)
                                                                            value_864 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_850, value_852, value_854, value_863)
                                                                            _stmt_stack[-1].append(value_864)
                                                                            value_865 = value_864
                                                                        local_t2p_l4873_8423ebc60c_865 = value_865
                                                                        _roots.scopes[-1].append(local_t2p_l4873_8423ebc60c_865)
                                                                    with _roots.heap.statement_context:
                                                                        value_867 = local_t2p_l4815_d4a7b79381_36.get()
                                                                        _stmt_stack[-1].append(value_867)
                                                                        value_868 = _Cell(value_867)
                                                                        _stmt_stack[-1].append(value_868)
                                                                        value_869 = local_t2p_l4873_8423ebc60c_865
                                                                        value_870 = _Cell(value_869)
                                                                        _stmt_stack[-1].append(value_870)
                                                                        value_871 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_868, value_870)
                                                                    value_872 = local_t2p_l4873_8423ebc60c_865
                                                                    value_873 = value_872
                                                                value_874 = _roots.keep(value_873)
                                                    else:
                                                        pass
                                            value_776()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_875 = local_t2p_l4849_a78f045438_573.get()
                                    _stmt_stack[-1].append(value_875)
                                    value_876 = _Cell(value_875)
                                    _stmt_stack[-1].append(value_876)
                                    value_877 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_876)
                                    _stmt_stack[-1].append(value_877)
                                    local_t2p_l4849_a78f045438_573.value = value_877
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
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
                                            value_878 = local_t2p_l4849_a78f045438_573.get()
                                            _stmt_stack[-1].append(value_878)
                                            value_879 = _Cell(value_878)
                                            _stmt_stack[-1].append(value_879)
                                            value_880 = _Cell("i")
                                            _stmt_stack[-1].append(value_880)
                                            value_881 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_879, value_880)
                                            _stmt_stack[-1].append(value_881)
                                            value_882 = _Cell(value_881)
                                            _stmt_stack[-1].append(value_882)
                                            value_883 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_882)
                                            _stmt_stack[-1].append(value_883)
                                            local_t2p_l4874_9c559fd729_883 = value_883
                                            _roots.scopes[-1].append(local_t2p_l4874_9c559fd729_883)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_885 = local_t2p_l4874_9c559fd729_883
                                            value_886 = _Cell(value_885)
                                            _stmt_stack[-1].append(value_886)
                                            value_887 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_887)
                                            value_888 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_886, value_887)
                                            _stmt_stack[-1].append(value_888)
                                            local_t2p_l4875_e2b7bce7f6_888 = value_888
                                            _roots.scopes[-1].append(local_t2p_l4875_e2b7bce7f6_888)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_890 = local_t2p_l4849_a78f045438_573.get()
                                            _stmt_stack[-1].append(value_890)
                                            value_891 = _Cell(value_890)
                                            _stmt_stack[-1].append(value_891)
                                            value_892 = local_t2p_l4875_e2b7bce7f6_888
                                            value_893 = _Cell(value_892)
                                            _stmt_stack[-1].append(value_893)
                                            value_894 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_891, value_893)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_895 = local_t2p_l4874_9c559fd729_883
                                        value_896 = value_895
                                except (_Return, _Thrown) as _stmt_error:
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
                                continue
                            except _Break:
                                break
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_897 = local_t2p_l4801_7d2cc3fdf6_1.get()
                        _stmt_stack[-1].append(value_897)
                        value_898 = _Cell(value_897)
                        _stmt_stack[-1].append(value_898)
                        value_899 = _Cell("rest")
                        _stmt_stack[-1].append(value_899)
                        value_900 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_898, value_899)
                        _stmt_stack[-1].append(value_900)
                        local_t2p_l4876_0a4aa37e51_900 = value_900
                        _roots.scopes[-1].append(local_t2p_l4876_0a4aa37e51_900)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_902 = local_t2p_l4876_0a4aa37e51_900
                    value_903 = _Cell(value_902)
                    _stmt_stack[-1].append(value_903)
                    value_904 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_903)
                    if value_904:
                        value_906 = local_t2p_l4815_d4a7b79381_36.get()
                        _stmt_stack[-1].append(value_906)
                        value_907 = _Cell(value_906)
                        _stmt_stack[-1].append(value_907)
                        value_908 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_907)
                        _stmt_stack[-1].append(value_908)
                        value_909 = _Cell(value_908)
                        _stmt_stack[-1].append(value_909)
                        value_910 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_909)
                        value_911 = not (value_910)
                        value_912 = value_911
                        value_913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_912,))
                        _stmt_stack[-1].append(value_913)
                        value_905 = value_913
                    else:
                        value_914 = local_t2p_l4876_0a4aa37e51_900
                        value_905 = value_914
                    value_915 = _roots.keep(value_905)
                value_916 = _Cell(value_915)
                _stmt_stack[-1].append(value_916)
                value_917 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_916)
                if value_917:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_918 = _Cell("i")
                            _stmt_stack[-1].append(value_918)
                            value_919 = _Cell(True)
                            _stmt_stack[-1].append(value_919)
                            value_920 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_918, value_919)
                            _stmt_stack[-1].append(value_920)
                            local_t2p_l4877_a223293d71_920 = _roots.bind(_Cell(value_920))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_922 = _Cell("rest")
                            _stmt_stack[-1].append(value_922)
                            value_923 = _Cell(False)
                            _stmt_stack[-1].append(value_923)
                            value_924 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_922, value_923)
                            _stmt_stack[-1].append(value_924)
                            local_t2p_l4878_053f4a50ce_924 = value_924
                            _roots.scopes[-1].append(local_t2p_l4878_053f4a50ce_924)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_926 = _Cell("seen")
                            _stmt_stack[-1].append(value_926)
                            value_927 = _Cell(True)
                            _stmt_stack[-1].append(value_927)
                            value_928 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_926, value_927)
                            _stmt_stack[-1].append(value_928)
                            local_t2p_l4879_23018b4869_928 = _roots.bind(_Cell(value_928))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_930 = local_t2p_l4877_a223293d71_920.get()
                            _stmt_stack[-1].append(value_930)
                            value_931 = _Cell(value_930)
                            _stmt_stack[-1].append(value_931)
                            value_932 = local_t2p_l4802_f77a654dd1_2.get()
                            _stmt_stack[-1].append(value_932)
                            value_933 = _Cell(value_932)
                            _stmt_stack[-1].append(value_933)
                            value_934 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_933)
                            _stmt_stack[-1].append(value_934)
                            value_935 = _Cell(value_934)
                            _stmt_stack[-1].append(value_935)
                            value_936 = _Cell("length")
                            _stmt_stack[-1].append(value_936)
                            value_937 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_935, value_936)
                            _stmt_stack[-1].append(value_937)
                            value_938 = _Cell(value_937)
                            _stmt_stack[-1].append(value_938)
                            value_939 = 1.0
                            value_940 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_939,))
                            _stmt_stack[-1].append(value_940)
                            value_941 = _Cell(value_940)
                            _stmt_stack[-1].append(value_941)
                            value_942 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSubtract_366606____685250664f(state, value_938, value_941)
                            _stmt_stack[-1].append(value_942)
                            value_943 = _Cell(value_942)
                            _stmt_stack[-1].append(value_943)
                            value_944 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_931, value_943)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_945 = local_t2p_l4878_053f4a50ce_924
                            value_946 = _Cell(value_945)
                            _stmt_stack[-1].append(value_946)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_947 = local_t2p_l4809_ce2337ba59_12.get()
                                    _stmt_stack[-1].append(value_947)
                                    value_948 = _Cell(value_947)
                                    _stmt_stack[-1].append(value_948)
                                    value_949 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_948)
                                    _stmt_stack[-1].append(value_949)
                                    local_t2p_l4880_d467fd5f5f_949 = value_949
                                    _roots.scopes[-1].append(local_t2p_l4880_d467fd5f5f_949)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_951 = local_t2p_l4880_d467fd5f5f_949
                                    value_952 = _Cell(value_951)
                                    _stmt_stack[-1].append(value_952)
                                    value_953 = "slice"
                                    value_954 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_953,))
                                    _stmt_stack[-1].append(value_954)
                                    value_955 = _Cell(value_954)
                                    _stmt_stack[-1].append(value_955)
                                    value_956 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_952, value_955)
                                    _stmt_stack[-1].append(value_956)
                                    local_t2p_l4881_d323ad1819_956 = value_956
                                    _roots.scopes[-1].append(local_t2p_l4881_d323ad1819_956)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_958 = local_t2p_l4880_d467fd5f5f_949
                                    value_959 = _Cell(value_958)
                                    _stmt_stack[-1].append(value_959)
                                    value_960 = local_t2p_l4881_d323ad1819_956
                                    value_961 = _Cell(value_960)
                                    _stmt_stack[-1].append(value_961)
                                    value_962 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_959, value_961)
                                    _stmt_stack[-1].append(value_962)
                                    local_t2p_l4882_e9863786b3_962 = value_962
                                    _roots.scopes[-1].append(local_t2p_l4882_e9863786b3_962)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_964 = local_t2p_l4882_e9863786b3_962
                                value_965 = _Cell(value_964)
                                _stmt_stack[-1].append(value_965)
                                value_966 = local_t2p_l4880_d467fd5f5f_949
                                value_967 = _Cell(value_966)
                                _stmt_stack[-1].append(value_967)
                                value_968 = local_t2p_l4881_d323ad1819_956
                                value_969 = _Cell(value_968)
                                _stmt_stack[-1].append(value_969)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_970 = local_t2p_l4802_f77a654dd1_2.get()
                                        _stmt_stack[-1].append(value_970)
                                        value_971 = _Cell(value_970)
                                        _stmt_stack[-1].append(value_971)
                                        value_972 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_971)
                                        _stmt_stack[-1].append(value_972)
                                        value_973 = _Cell(value_972)
                                        _stmt_stack[-1].append(value_973)
                                        value_974 = _Cell("length")
                                        _stmt_stack[-1].append(value_974)
                                        value_975 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_973, value_974)
                                        _stmt_stack[-1].append(value_975)
                                        value_976 = _Cell(value_975)
                                        _stmt_stack[-1].append(value_976)
                                        value_977 = _roots.keep(_Vector([value_976], 1))
                                        local_t2p_l4883_0c3862572f_977 = _roots.bind(_Cell(value_977))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_979 = _roots.keep(local_t2p_l4883_0c3862572f_977)
                                    value_980 = value_979
                                value_981 = _Cell(value_980)
                                _stmt_stack[-1].append(value_981)
                                value_982 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_965, value_967, value_969, value_981)
                                _stmt_stack[-1].append(value_982)
                                value_983 = value_982
                            value_984 = _Cell(value_983)
                            _stmt_stack[-1].append(value_984)
                            value_985 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_946, value_984)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_986 = local_t2p_l4879_23018b4869_928.get()
                            _stmt_stack[-1].append(value_986)
                            value_987 = _Cell(value_986)
                            _stmt_stack[-1].append(value_987)
                            value_988 = local_t2p_l4807_1e3c2d6e07_7.get()
                            _stmt_stack[-1].append(value_988)
                            value_989 = _Cell(value_988)
                            _stmt_stack[-1].append(value_989)
                            value_990 = _Cell("issues")
                            _stmt_stack[-1].append(value_990)
                            value_991 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_989, value_990)
                            _stmt_stack[-1].append(value_991)
                            value_992 = _Cell(value_991)
                            _stmt_stack[-1].append(value_992)
                            value_993 = _Cell("length")
                            _stmt_stack[-1].append(value_993)
                            value_994 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_992, value_993)
                            _stmt_stack[-1].append(value_994)
                            value_995 = _Cell(value_994)
                            _stmt_stack[-1].append(value_995)
                            value_996 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_987, value_995)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_997 = local_t2p_l4878_053f4a50ce_924
                                    value_998 = _Cell(value_997)
                                    _stmt_stack[-1].append(value_998)
                                    value_999 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_998)
                                    _stmt_stack[-1].append(value_999)
                                    value_1000 = _Cell(value_999)
                                    _stmt_stack[-1].append(value_1000)
                                    value_1001 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1000)
                                    _stmt_stack[-1].append(value_1001)
                                    local_t2p_l4884_27153daa53_1001 = _roots.bind(_Cell(value_1001))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1003 = local_t2p_l4884_27153daa53_1001.get()
                                    _stmt_stack[-1].append(value_1003)
                                    value_1004 = _Cell(value_1003)
                                    _stmt_stack[-1].append(value_1004)
                                    value_1005 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1005)
                                    value_1006 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1004, value_1005)
                                    local_t2p_l4885_8d01d64fce_1006 = value_1006
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1008 = None
                                    try:
                                        try:
                                            def value_1010():
                                                nonlocal local_t2p_l4885_8d01d64fce_1006
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_1011 = local_t2p_l4885_8d01d64fce_1006
                                                            value_1012 = value_1011 >= 0.0
                                                            value_1013 = value_1012
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_1013:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1014 = local_t2p_l4884_27153daa53_1001.get()
                                                                    _stmt_stack[-1].append(value_1014)
                                                                    value_1015 = _Cell(value_1014)
                                                                    _stmt_stack[-1].append(value_1015)
                                                                    value_1016 = local_t2p_l4885_8d01d64fce_1006
                                                                    value_1017 = _Cell(value_1016)
                                                                    _stmt_stack[-1].append(value_1017)
                                                                    value_1018 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1015, value_1017)
                                                                    _stmt_stack[-1].append(value_1018)
                                                                    local_t2p_l4886_e07747d034_1018 = value_1018
                                                                    _roots.scopes[-1].append(local_t2p_l4886_e07747d034_1018)
                                                                with _roots.heap.statement_context:
                                                                    value_1020 = _Cell("result")
                                                                    _stmt_stack[-1].append(value_1020)
                                                                    value_1021 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_1021)
                                                                    value_1022 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1020, value_1021)
                                                                    _stmt_stack[-1].append(value_1022)
                                                                    local_t2p_l4887_27d478ec9a_1022 = _roots.bind(_Cell(value_1022))
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1024 = local_t2p_l4814_bb22a7db52_32.get()
                                                                            _stmt_stack[-1].append(value_1024)
                                                                            value_1025 = _Cell(value_1024)
                                                                            _stmt_stack[-1].append(value_1025)
                                                                            value_1026 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1025)
                                                                            _stmt_stack[-1].append(value_1026)
                                                                            local_t2p_l4888_7ca8987f92_1026 = value_1026
                                                                            _roots.scopes[-1].append(local_t2p_l4888_7ca8987f92_1026)
                                                                        value_1028 = local_t2p_l4888_7ca8987f92_1026
                                                                        value_1029 = _Cell(value_1028)
                                                                        _stmt_stack[-1].append(value_1029)
                                                                        value_1030 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1029)
                                                                        if value_1030:
                                                                            value_1032 = local_t2p_l4807_1e3c2d6e07_7.get()
                                                                            _stmt_stack[-1].append(value_1032)
                                                                            value_1033 = _Cell(value_1032)
                                                                            _stmt_stack[-1].append(value_1033)
                                                                            value_1034 = _Cell("issues")
                                                                            _stmt_stack[-1].append(value_1034)
                                                                            value_1035 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1033, value_1034)
                                                                            _stmt_stack[-1].append(value_1035)
                                                                            value_1036 = _Cell(value_1035)
                                                                            _stmt_stack[-1].append(value_1036)
                                                                            value_1037 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_1037)
                                                                            value_1038 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1036, value_1037)
                                                                            _stmt_stack[-1].append(value_1038)
                                                                            value_1039 = _Cell(value_1038)
                                                                            _stmt_stack[-1].append(value_1039)
                                                                            value_1040 = local_t2p_l4879_23018b4869_928.get()
                                                                            _stmt_stack[-1].append(value_1040)
                                                                            value_1041 = _Cell(value_1040)
                                                                            _stmt_stack[-1].append(value_1041)
                                                                            value_1042 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1041)
                                                                            _stmt_stack[-1].append(value_1042)
                                                                            value_1043 = _Cell(value_1042)
                                                                            _stmt_stack[-1].append(value_1043)
                                                                            value_1044 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1039, value_1043)
                                                                            value_1045 = not (value_1044)
                                                                            value_1046 = value_1045
                                                                            value_1047 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1046,))
                                                                            _stmt_stack[-1].append(value_1047)
                                                                            value_1031 = value_1047
                                                                        else:
                                                                            value_1048 = local_t2p_l4888_7ca8987f92_1026
                                                                            value_1031 = value_1048
                                                                        value_1049 = _roots.keep(value_1031)
                                                                    value_1050 = _Cell(value_1049)
                                                                    _stmt_stack[-1].append(value_1050)
                                                                    value_1051 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1050)
                                                                    if value_1051:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1052 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                    _stmt_stack[-1].append(value_1052)
                                                                                    value_1053 = _Cell(value_1052)
                                                                                    _stmt_stack[-1].append(value_1053)
                                                                                    value_1054 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1053)
                                                                                    _stmt_stack[-1].append(value_1054)
                                                                                    local_t2p_l4889_63405aa59b_1054 = value_1054
                                                                                    _roots.scopes[-1].append(local_t2p_l4889_63405aa59b_1054)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1056 = local_t2p_l4889_63405aa59b_1054
                                                                                    value_1057 = _Cell(value_1056)
                                                                                    _stmt_stack[-1].append(value_1057)
                                                                                    value_1058 = "aborted"
                                                                                    value_1059 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1058,))
                                                                                    _stmt_stack[-1].append(value_1059)
                                                                                    value_1060 = _Cell(value_1059)
                                                                                    _stmt_stack[-1].append(value_1060)
                                                                                    value_1061 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1057, value_1060)
                                                                                    _stmt_stack[-1].append(value_1061)
                                                                                    local_t2p_l4890_1644340970_1061 = value_1061
                                                                                    _roots.scopes[-1].append(local_t2p_l4890_1644340970_1061)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1063 = local_t2p_l4889_63405aa59b_1054
                                                                                    value_1064 = _Cell(value_1063)
                                                                                    _stmt_stack[-1].append(value_1064)
                                                                                    value_1065 = local_t2p_l4890_1644340970_1061
                                                                                    value_1066 = _Cell(value_1065)
                                                                                    _stmt_stack[-1].append(value_1066)
                                                                                    value_1067 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1064, value_1066)
                                                                                    _stmt_stack[-1].append(value_1067)
                                                                                    local_t2p_l4891_3cbce3f29a_1067 = value_1067
                                                                                    _roots.scopes[-1].append(local_t2p_l4891_3cbce3f29a_1067)
                                                                                value_1069 = local_t2p_l4891_3cbce3f29a_1067
                                                                                value_1070 = _Cell(value_1069)
                                                                                _stmt_stack[-1].append(value_1070)
                                                                                value_1071 = local_t2p_l4889_63405aa59b_1054
                                                                                value_1072 = _Cell(value_1071)
                                                                                _stmt_stack[-1].append(value_1072)
                                                                                value_1073 = local_t2p_l4890_1644340970_1061
                                                                                value_1074 = _Cell(value_1073)
                                                                                _stmt_stack[-1].append(value_1074)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1075 = local_t2p_l4807_1e3c2d6e07_7.get()
                                                                                        _stmt_stack[-1].append(value_1075)
                                                                                        value_1076 = _Cell(value_1075)
                                                                                        _stmt_stack[-1].append(value_1076)
                                                                                        value_1077 = local_t2p_l4879_23018b4869_928.get()
                                                                                        _stmt_stack[-1].append(value_1077)
                                                                                        value_1078 = _Cell(value_1077)
                                                                                        _stmt_stack[-1].append(value_1078)
                                                                                        value_1079 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1078)
                                                                                        _stmt_stack[-1].append(value_1079)
                                                                                        value_1080 = _Cell(value_1079)
                                                                                        _stmt_stack[-1].append(value_1080)
                                                                                        value_1081 = _roots.keep(_Vector([value_1076, value_1080], 2))
                                                                                        local_t2p_l4892_4899669424_1081 = _roots.bind(_Cell(value_1081))
                                                                                    value_1083 = _roots.keep(local_t2p_l4892_4899669424_1081)
                                                                                    value_1084 = value_1083
                                                                                value_1085 = _Cell(value_1084)
                                                                                _stmt_stack[-1].append(value_1085)
                                                                                value_1086 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1070, value_1072, value_1074, value_1085)
                                                                                _stmt_stack[-1].append(value_1086)
                                                                                value_1087 = value_1086
                                                                            value_1088 = _Cell(value_1087)
                                                                            _stmt_stack[-1].append(value_1088)
                                                                            value_1089 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1088)
                                                                            if value_1089:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Break()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1090 = local_t2p_l4807_1e3c2d6e07_7.get()
                                                                                        _stmt_stack[-1].append(value_1090)
                                                                                        value_1091 = _Cell(value_1090)
                                                                                        _stmt_stack[-1].append(value_1091)
                                                                                        value_1092 = _Cell("issues")
                                                                                        _stmt_stack[-1].append(value_1092)
                                                                                        value_1093 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1091, value_1092)
                                                                                        _stmt_stack[-1].append(value_1093)
                                                                                        value_1094 = _Cell(value_1093)
                                                                                        _stmt_stack[-1].append(value_1094)
                                                                                        value_1095 = _Cell("length")
                                                                                        _stmt_stack[-1].append(value_1095)
                                                                                        value_1096 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1094, value_1095)
                                                                                        _stmt_stack[-1].append(value_1096)
                                                                                        local_t2p_l4893_a11011b32d_1096 = value_1096
                                                                                        _roots.scopes[-1].append(local_t2p_l4893_a11011b32d_1096)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1098 = local_t2p_l4879_23018b4869_928.get()
                                                                                        _stmt_stack[-1].append(value_1098)
                                                                                        value_1099 = _Cell(value_1098)
                                                                                        _stmt_stack[-1].append(value_1099)
                                                                                        value_1100 = local_t2p_l4893_a11011b32d_1096
                                                                                        value_1101 = _Cell(value_1100)
                                                                                        _stmt_stack[-1].append(value_1101)
                                                                                        value_1102 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1099, value_1101)
                                                                                    value_1103 = local_t2p_l4893_a11011b32d_1096
                                                                                    value_1104 = value_1103
                                                                                value_1105 = _roots.keep(value_1104)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1106 = local_t2p_l4877_a223293d71_920.get()
                                                                            _stmt_stack[-1].append(value_1106)
                                                                            value_1107 = _Cell(value_1106)
                                                                            _stmt_stack[-1].append(value_1107)
                                                                            value_1108 = _Cell("i")
                                                                            _stmt_stack[-1].append(value_1108)
                                                                            value_1109 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1107, value_1108)
                                                                            _stmt_stack[-1].append(value_1109)
                                                                            value_1110 = _Cell(value_1109)
                                                                            _stmt_stack[-1].append(value_1110)
                                                                            value_1111 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_1110)
                                                                            _stmt_stack[-1].append(value_1111)
                                                                            local_t2p_l4894_ef1340cc76_1111 = value_1111
                                                                            _roots.scopes[-1].append(local_t2p_l4894_ef1340cc76_1111)
                                                                        with _roots.heap.statement_context:
                                                                            value_1113 = local_t2p_l4894_ef1340cc76_1111
                                                                            value_1114 = _Cell(value_1113)
                                                                            _stmt_stack[-1].append(value_1114)
                                                                            value_1115 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_1115)
                                                                            value_1116 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_1114, value_1115)
                                                                            _stmt_stack[-1].append(value_1116)
                                                                            local_t2p_l4895_49a31a919b_1116 = value_1116
                                                                            _roots.scopes[-1].append(local_t2p_l4895_49a31a919b_1116)
                                                                        with _roots.heap.statement_context:
                                                                            value_1118 = local_t2p_l4877_a223293d71_920.get()
                                                                            _stmt_stack[-1].append(value_1118)
                                                                            value_1119 = _Cell(value_1118)
                                                                            _stmt_stack[-1].append(value_1119)
                                                                            value_1120 = local_t2p_l4895_49a31a919b_1116
                                                                            value_1121 = _Cell(value_1120)
                                                                            _stmt_stack[-1].append(value_1121)
                                                                            value_1122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1119, value_1121)
                                                                        value_1123 = local_t2p_l4894_ef1340cc76_1111
                                                                        value_1124 = value_1123
                                                                with _roots.heap.statement_context:
                                                                    value_1125 = local_t2p_l4887_27d478ec9a_1022.get()
                                                                    _stmt_stack[-1].append(value_1125)
                                                                    value_1126 = _Cell(value_1125)
                                                                    _stmt_stack[-1].append(value_1126)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1127 = local_t2p_l4801_7d2cc3fdf6_1.get()
                                                                            _stmt_stack[-1].append(value_1127)
                                                                            value_1128 = _Cell(value_1127)
                                                                            _stmt_stack[-1].append(value_1128)
                                                                            value_1129 = _Cell("rest")
                                                                            _stmt_stack[-1].append(value_1129)
                                                                            value_1130 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1128, value_1129)
                                                                            _stmt_stack[-1].append(value_1130)
                                                                            value_1131 = _Cell(value_1130)
                                                                            _stmt_stack[-1].append(value_1131)
                                                                            value_1132 = _Cell("_zod")
                                                                            _stmt_stack[-1].append(value_1132)
                                                                            value_1133 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1131, value_1132)
                                                                            _stmt_stack[-1].append(value_1133)
                                                                            local_t2p_l4896_41467340ac_1133 = value_1133
                                                                            _roots.scopes[-1].append(local_t2p_l4896_41467340ac_1133)
                                                                        with _roots.heap.statement_context:
                                                                            value_1135 = local_t2p_l4896_41467340ac_1133
                                                                            value_1136 = _Cell(value_1135)
                                                                            _stmt_stack[-1].append(value_1136)
                                                                            value_1137 = "run"
                                                                            value_1138 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1137,))
                                                                            _stmt_stack[-1].append(value_1138)
                                                                            value_1139 = _Cell(value_1138)
                                                                            _stmt_stack[-1].append(value_1139)
                                                                            value_1140 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1136, value_1139)
                                                                            _stmt_stack[-1].append(value_1140)
                                                                            local_t2p_l4897_ff44e36c1f_1140 = value_1140
                                                                            _roots.scopes[-1].append(local_t2p_l4897_ff44e36c1f_1140)
                                                                        with _roots.heap.statement_context:
                                                                            value_1142 = local_t2p_l4896_41467340ac_1133
                                                                            value_1143 = _Cell(value_1142)
                                                                            _stmt_stack[-1].append(value_1143)
                                                                            value_1144 = local_t2p_l4897_ff44e36c1f_1140
                                                                            value_1145 = _Cell(value_1144)
                                                                            _stmt_stack[-1].append(value_1145)
                                                                            value_1146 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1143, value_1145)
                                                                            _stmt_stack[-1].append(value_1146)
                                                                            local_t2p_l4898_f74b52ea0f_1146 = value_1146
                                                                            _roots.scopes[-1].append(local_t2p_l4898_f74b52ea0f_1146)
                                                                        value_1148 = local_t2p_l4898_f74b52ea0f_1146
                                                                        value_1149 = _Cell(value_1148)
                                                                        _stmt_stack[-1].append(value_1149)
                                                                        value_1150 = local_t2p_l4896_41467340ac_1133
                                                                        value_1151 = _Cell(value_1150)
                                                                        _stmt_stack[-1].append(value_1151)
                                                                        value_1152 = local_t2p_l4897_ff44e36c1f_1140
                                                                        value_1153 = _Cell(value_1152)
                                                                        _stmt_stack[-1].append(value_1153)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1154 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                        _stmt_stack[-1].append(value_1154)
                                                                                        local_t2p_l4899_7bdbeac09d_1154 = value_1154
                                                                                        _roots.scopes[-1].append(local_t2p_l4899_7bdbeac09d_1154)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1156 = local_t2p_l4899_7bdbeac09d_1154
                                                                                        value_1157 = _Cell(value_1156)
                                                                                        _stmt_stack[-1].append(value_1157)
                                                                                        value_1158 = _Cell("value")
                                                                                        _stmt_stack[-1].append(value_1158)
                                                                                        value_1159 = local_t2p_l4886_e07747d034_1018
                                                                                        value_1160 = _Cell(value_1159)
                                                                                        _stmt_stack[-1].append(value_1160)
                                                                                        value_1161 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1157, value_1158, value_1160)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1162 = local_t2p_l4899_7bdbeac09d_1154
                                                                                        value_1163 = _Cell(value_1162)
                                                                                        _stmt_stack[-1].append(value_1163)
                                                                                        value_1164 = _Cell("issues")
                                                                                        _stmt_stack[-1].append(value_1164)
                                                                                        def value_1165():
                                                                                            nonlocal local_t2p_l4885_8d01d64fce_1006
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_1166 = _Vector([], 0)
                                                                                                    local_t2p_l4900_ab49ce3fc1_1166 = _roots.bind(_Cell(value_1166))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_1168 = _roots.keep(local_t2p_l4900_ab49ce3fc1_1166)
                                                                                                value_1169 = value_1168
                                                                                            return value_1169
                                                                                        value_1170 = _roots.keep(value_1165())
                                                                                        value_1171 = _Cell(value_1170)
                                                                                        _stmt_stack[-1].append(value_1171)
                                                                                        value_1172 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_1171)
                                                                                        _stmt_stack[-1].append(value_1172)
                                                                                        value_1173 = _Cell(value_1172)
                                                                                        _stmt_stack[-1].append(value_1173)
                                                                                        value_1174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1163, value_1164, value_1173)
                                                                                    value_1175 = local_t2p_l4899_7bdbeac09d_1154
                                                                                    value_1176 = value_1175
                                                                                value_1177 = _Cell(value_1176)
                                                                                _stmt_stack[-1].append(value_1177)
                                                                                value_1178 = local_t2p_l4808_4d03ff5f86_8.get()
                                                                                _stmt_stack[-1].append(value_1178)
                                                                                value_1179 = _Cell(value_1178)
                                                                                _stmt_stack[-1].append(value_1179)
                                                                                value_1180 = _roots.keep(_Vector([value_1177, value_1179], 2))
                                                                                local_t2p_l4901_addf4de9f4_1180 = _roots.bind(_Cell(value_1180))
                                                                            value_1182 = _roots.keep(local_t2p_l4901_addf4de9f4_1180)
                                                                            value_1183 = value_1182
                                                                        value_1184 = _Cell(value_1183)
                                                                        _stmt_stack[-1].append(value_1184)
                                                                        value_1185 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1149, value_1151, value_1153, value_1184)
                                                                        _stmt_stack[-1].append(value_1185)
                                                                        value_1186 = value_1185
                                                                    value_1187 = _Cell(value_1186)
                                                                    _stmt_stack[-1].append(value_1187)
                                                                    value_1188 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1126, value_1187)
                                                                with _roots.heap.statement_context:
                                                                    value_1189 = local_t2p_l4887_27d478ec9a_1022.get()
                                                                    _stmt_stack[-1].append(value_1189)
                                                                    value_1190 = _Cell(value_1189)
                                                                    _stmt_stack[-1].append(value_1190)
                                                                    value_1191 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1190)
                                                                    _stmt_stack[-1].append(value_1191)
                                                                    value_1192 = _Cell(value_1191)
                                                                    _stmt_stack[-1].append(value_1192)
                                                                    value_1193 = _Cell("Promise")
                                                                    _stmt_stack[-1].append(value_1193)
                                                                    value_1194 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1194)
                                                                    value_1195 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1193, value_1194)
                                                                    _stmt_stack[-1].append(value_1195)
                                                                    value_1196 = _Cell(value_1195)
                                                                    _stmt_stack[-1].append(value_1196)
                                                                    value_1197 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_1192, value_1196)
                                                                    value_1198 = value_1197
                                                                    value_1199 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1198,))
                                                                    _stmt_stack[-1].append(value_1199)
                                                                    value_1200 = _Cell(value_1199)
                                                                    _stmt_stack[-1].append(value_1200)
                                                                    value_1201 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1200)
                                                                    if value_1201:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1202 = local_t2p_l4810_888f0ee412_16.get()
                                                                                    _stmt_stack[-1].append(value_1202)
                                                                                    value_1203 = _Cell(value_1202)
                                                                                    _stmt_stack[-1].append(value_1203)
                                                                                    value_1204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1203)
                                                                                    _stmt_stack[-1].append(value_1204)
                                                                                    local_t2p_l4902_4e03d7b109_1204 = value_1204
                                                                                    _roots.scopes[-1].append(local_t2p_l4902_4e03d7b109_1204)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1206 = local_t2p_l4902_4e03d7b109_1204
                                                                                    value_1207 = _Cell(value_1206)
                                                                                    _stmt_stack[-1].append(value_1207)
                                                                                    value_1208 = "push"
                                                                                    value_1209 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1208,))
                                                                                    _stmt_stack[-1].append(value_1209)
                                                                                    value_1210 = _Cell(value_1209)
                                                                                    _stmt_stack[-1].append(value_1210)
                                                                                    value_1211 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1207, value_1210)
                                                                                    _stmt_stack[-1].append(value_1211)
                                                                                    local_t2p_l4903_551a96ada0_1211 = value_1211
                                                                                    _roots.scopes[-1].append(local_t2p_l4903_551a96ada0_1211)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1213 = local_t2p_l4902_4e03d7b109_1204
                                                                                    value_1214 = _Cell(value_1213)
                                                                                    _stmt_stack[-1].append(value_1214)
                                                                                    value_1215 = local_t2p_l4903_551a96ada0_1211
                                                                                    value_1216 = _Cell(value_1215)
                                                                                    _stmt_stack[-1].append(value_1216)
                                                                                    value_1217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1214, value_1216)
                                                                                    _stmt_stack[-1].append(value_1217)
                                                                                    local_t2p_l4904_17f51e43d1_1217 = value_1217
                                                                                    _roots.scopes[-1].append(local_t2p_l4904_17f51e43d1_1217)
                                                                                value_1219 = local_t2p_l4904_17f51e43d1_1217
                                                                                value_1220 = _Cell(value_1219)
                                                                                _stmt_stack[-1].append(value_1220)
                                                                                value_1221 = local_t2p_l4902_4e03d7b109_1204
                                                                                value_1222 = _Cell(value_1221)
                                                                                _stmt_stack[-1].append(value_1222)
                                                                                value_1223 = local_t2p_l4903_551a96ada0_1211
                                                                                value_1224 = _Cell(value_1223)
                                                                                _stmt_stack[-1].append(value_1224)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        def value_1225():
                                                                                            nonlocal local_t2p_l4885_8d01d64fce_1006
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1226 = local_t2p_l4887_27d478ec9a_1022.get()
                                                                                                    _stmt_stack[-1].append(value_1226)
                                                                                                    value_1227 = _Cell(value_1226)
                                                                                                    _stmt_stack[-1].append(value_1227)
                                                                                                    value_1228 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1227)
                                                                                                    _stmt_stack[-1].append(value_1228)
                                                                                                    local_t2p_l4905_f1efc9a321_1228 = value_1228
                                                                                                    _roots.scopes[-1].append(local_t2p_l4905_f1efc9a321_1228)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1230 = local_t2p_l4905_f1efc9a321_1228
                                                                                                    value_1231 = _Cell(value_1230)
                                                                                                    _stmt_stack[-1].append(value_1231)
                                                                                                    value_1232 = "then"
                                                                                                    value_1233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1232,))
                                                                                                    _stmt_stack[-1].append(value_1233)
                                                                                                    value_1234 = _Cell(value_1233)
                                                                                                    _stmt_stack[-1].append(value_1234)
                                                                                                    value_1235 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1231, value_1234)
                                                                                                    _stmt_stack[-1].append(value_1235)
                                                                                                    local_t2p_l4906_8fe89ddadc_1235 = value_1235
                                                                                                    _roots.scopes[-1].append(local_t2p_l4906_8fe89ddadc_1235)
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1237 = local_t2p_l4905_f1efc9a321_1228
                                                                                                    value_1238 = _Cell(value_1237)
                                                                                                    _stmt_stack[-1].append(value_1238)
                                                                                                    value_1239 = local_t2p_l4906_8fe89ddadc_1235
                                                                                                    value_1240 = _Cell(value_1239)
                                                                                                    _stmt_stack[-1].append(value_1240)
                                                                                                    value_1241 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1238, value_1240)
                                                                                                    _stmt_stack[-1].append(value_1241)
                                                                                                    local_t2p_l4907_db91ca009c_1241 = value_1241
                                                                                                    _roots.scopes[-1].append(local_t2p_l4907_db91ca009c_1241)
                                                                                                value_1243 = local_t2p_l4907_db91ca009c_1241
                                                                                                value_1244 = _Cell(value_1243)
                                                                                                _stmt_stack[-1].append(value_1244)
                                                                                                value_1245 = local_t2p_l4905_f1efc9a321_1228
                                                                                                value_1246 = _Cell(value_1245)
                                                                                                _stmt_stack[-1].append(value_1246)
                                                                                                value_1247 = local_t2p_l4906_8fe89ddadc_1235
                                                                                                value_1248 = _Cell(value_1247)
                                                                                                _stmt_stack[-1].append(value_1248)
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1249 = _Cell("")
                                                                                                        _stmt_stack[-1].append(value_1249)
                                                                                                        value_1250 = _Cell(1.0)
                                                                                                        _stmt_stack[-1].append(value_1250)
                                                                                                        value_1251 = _Cell("(r) => handleTupleResult(r, payload, i)")
                                                                                                        _stmt_stack[-1].append(value_1251)
                                                                                                        value_1252 = _Cell(False)
                                                                                                        _stmt_stack[-1].append(value_1252)
                                                                                                        value_1253 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_1253)
                                                                                                        value_1254 = local_t2p_l4807_1e3c2d6e07_7.get()
                                                                                                        _stmt_stack[-1].append(value_1254)
                                                                                                        value_1255 = _Cell(value_1254)
                                                                                                        _stmt_stack[-1].append(value_1255)
                                                                                                        value_1256 = local_t2p_l4877_a223293d71_920.get()
                                                                                                        _stmt_stack[-1].append(value_1256)
                                                                                                        value_1257 = _Cell(value_1256)
                                                                                                        _stmt_stack[-1].append(value_1257)
                                                                                                        def value_1258(capture0, capture1):
                                                                                                            def invoke(argument2, argument3, argument4, argument5):
                                                                                                                return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_163c0e059d(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                                                                                            def clone():
                                                                                                                value_1259 = capture0.get()
                                                                                                                value_1260 = _storage._copy_e18b50ad06c684(value_1259, True)
                                                                                                                value_1261 = _Cell(value_1260)
                                                                                                                value_1262 = capture1.get()
                                                                                                                value_1263 = _Cell(value_1262)
                                                                                                                return value_1258(value_1261, value_1263)
                                                                                                            return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_163c0e059d, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_163c0e059d), (state, capture0, capture1,))
                                                                                                        value_1264 = _roots.keep(value_1258(value_1255, value_1257))
                                                                                                        value_1265 = _Cell(value_1264)
                                                                                                        _stmt_stack[-1].append(value_1265)
                                                                                                        value_1266 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1249, value_1250, value_1251, value_1252, value_1253, value_1265)
                                                                                                        _stmt_stack[-1].append(value_1266)
                                                                                                        value_1267 = _Cell(value_1266)
                                                                                                        _stmt_stack[-1].append(value_1267)
                                                                                                        value_1268 = _roots.keep(_Vector([value_1267], 1))
                                                                                                        local_t2p_l4908_6ee451c835_1268 = _roots.bind(_Cell(value_1268))
                                                                                                    value_1270 = _roots.keep(local_t2p_l4908_6ee451c835_1268)
                                                                                                    value_1271 = value_1270
                                                                                                value_1272 = _Cell(value_1271)
                                                                                                _stmt_stack[-1].append(value_1272)
                                                                                                value_1273 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1244, value_1246, value_1248, value_1272)
                                                                                                _stmt_stack[-1].append(value_1273)
                                                                                                value_1274 = value_1273
                                                                                            return value_1274
                                                                                        value_1275 = _roots.keep(value_1225())
                                                                                        value_1276 = _Cell(value_1275)
                                                                                        _stmt_stack[-1].append(value_1276)
                                                                                        value_1277 = _roots.keep(_Vector([value_1276], 1))
                                                                                        local_t2p_l4909_67e1ba13dd_1277 = _roots.bind(_Cell(value_1277))
                                                                                    value_1279 = _roots.keep(local_t2p_l4909_67e1ba13dd_1277)
                                                                                    value_1280 = value_1279
                                                                                value_1281 = _Cell(value_1280)
                                                                                _stmt_stack[-1].append(value_1281)
                                                                                value_1282 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1220, value_1222, value_1224, value_1281)
                                                                                _stmt_stack[-1].append(value_1282)
                                                                                value_1283 = value_1282
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            value_1284 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:65155")
                                                                            _stmt_stack[-1].append(value_1284)
                                                                            value_1285 = _Cell("handleTupleResult")
                                                                            _stmt_stack[-1].append(value_1285)
                                                                            value_1286 = _Cell(3.0)
                                                                            _stmt_stack[-1].append(value_1286)
                                                                            value_1287 = _Cell("function handleTupleResult(result, final, index) {\n    if (result.issues.length) {\n        final.issues.push(...util.prefixIssues(index, result.issues));\n    }\n    final.value[index] = result.value;\n}")
                                                                            _stmt_stack[-1].append(value_1287)
                                                                            value_1288 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1288)
                                                                            value_1289 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1289)
                                                                            def value_1290():
                                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e913b0cb66(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                def clone():
                                                                                    return value_1290()
                                                                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e913b0cb66, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_e913b0cb66), (state, ))
                                                                            value_1291 = _roots.keep(value_1290())
                                                                            value_1292 = _Cell(value_1291)
                                                                            _stmt_stack[-1].append(value_1292)
                                                                            value_1293 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1284, value_1285, value_1286, value_1287, value_1288, value_1289, value_1292)
                                                                            _stmt_stack[-1].append(value_1293)
                                                                            value_1294 = _Cell(value_1293)
                                                                            _stmt_stack[-1].append(value_1294)
                                                                            value_1295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                            _stmt_stack[-1].append(value_1295)
                                                                            value_1296 = _Cell(value_1295)
                                                                            _stmt_stack[-1].append(value_1296)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1297 = local_t2p_l4887_27d478ec9a_1022.get()
                                                                                    _stmt_stack[-1].append(value_1297)
                                                                                    value_1298 = _Cell(value_1297)
                                                                                    _stmt_stack[-1].append(value_1298)
                                                                                    value_1299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1298)
                                                                                    _stmt_stack[-1].append(value_1299)
                                                                                    value_1300 = _Cell(value_1299)
                                                                                    _stmt_stack[-1].append(value_1300)
                                                                                    value_1301 = local_t2p_l4807_1e3c2d6e07_7.get()
                                                                                    _stmt_stack[-1].append(value_1301)
                                                                                    value_1302 = _Cell(value_1301)
                                                                                    _stmt_stack[-1].append(value_1302)
                                                                                    value_1303 = local_t2p_l4877_a223293d71_920.get()
                                                                                    _stmt_stack[-1].append(value_1303)
                                                                                    value_1304 = _Cell(value_1303)
                                                                                    _stmt_stack[-1].append(value_1304)
                                                                                    value_1305 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1304)
                                                                                    _stmt_stack[-1].append(value_1305)
                                                                                    value_1306 = _Cell(value_1305)
                                                                                    _stmt_stack[-1].append(value_1306)
                                                                                    value_1307 = _roots.keep(_Vector([value_1300, value_1302, value_1306], 3))
                                                                                    local_t2p_l4910_608496480d_1307 = _roots.bind(_Cell(value_1307))
                                                                                value_1309 = _roots.keep(local_t2p_l4910_608496480d_1307)
                                                                                value_1310 = value_1309
                                                                            value_1311 = _Cell(value_1310)
                                                                            _stmt_stack[-1].append(value_1311)
                                                                            value_1312 = _Cell("handleTupleResult")
                                                                            _stmt_stack[-1].append(value_1312)
                                                                            value_1313 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_1313)
                                                                            value_1314 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1294, value_1296, value_1311, value_1312, value_1313)
                                                                            _stmt_stack[-1].append(value_1314)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_1315 = local_t2p_l4884_27153daa53_1001.get()
                                                                _stmt_stack[-1].append(value_1315)
                                                                value_1316 = _Cell(value_1315)
                                                                _stmt_stack[-1].append(value_1316)
                                                                value_1317 = local_t2p_l4885_8d01d64fce_1006
                                                                value_1318 = value_1317 + 1.0
                                                                value_1319 = _Cell(value_1318)
                                                                _stmt_stack[-1].append(value_1319)
                                                                value_1320 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1316, value_1319)
                                                                local_t2p_l4885_8d01d64fce_1006 = value_1320
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_1010()
                                        except _Thrown as value_1009:
                                            if value_1009.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l4911_7491c6d8dd_1320 = _roots.bind(_Cell(value_1009.value))
                                                    with _roots.heap.statement_context:
                                                        value_1322 = None
                                                        try:
                                                            try:
                                                                def value_1324():
                                                                    nonlocal local_t2p_l4885_8d01d64fce_1006
                                                                    with _roots.heap.statement_context:
                                                                        value_1325 = local_t2p_l4884_27153daa53_1001.get()
                                                                        _stmt_stack[-1].append(value_1325)
                                                                        value_1326 = _Cell(value_1325)
                                                                        _stmt_stack[-1].append(value_1326)
                                                                        value_1327 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1326)
                                                                value_1324()
                                                            except _Thrown as value_1323:
                                                                if value_1323.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l4912_917a45e32a_1327 = _roots.bind(_Cell(value_1323.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_1323:
                                                            value_1322 = value_1323
                                                        if not isinstance(value_1322, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_1322):
                                                                    pass
                                                            except BaseException as value_1323:
                                                                value_1322 = value_1323
                                                        if value_1322 is not None:
                                                            raise value_1322
                                                    with _roots.heap.statement_context:
                                                        value_1329 = local_t2p_l4911_7491c6d8dd_1320.get()
                                                        _stmt_stack[-1].append(value_1329)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_1329, True)
                                            else:
                                                raise
                                    except BaseException as value_1009:
                                        value_1008 = value_1009
                                    if not isinstance(value_1008, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_1008):
                                                def value_1330():
                                                    nonlocal local_t2p_l4885_8d01d64fce_1006
                                                    with _roots.heap.statement_context:
                                                        value_1331 = local_t2p_l4884_27153daa53_1001.get()
                                                        _stmt_stack[-1].append(value_1331)
                                                        value_1332 = _Cell(value_1331)
                                                        _stmt_stack[-1].append(value_1332)
                                                        value_1333 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1332)
                                                value_1330()
                                        except BaseException as value_1009:
                                            value_1008 = value_1009
                                    if value_1008 is not None:
                                        raise value_1008
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_1334 = local_t2p_l4810_888f0ee412_16.get()
                _stmt_stack[-1].append(value_1334)
                value_1335 = _Cell(value_1334)
                _stmt_stack[-1].append(value_1335)
                value_1336 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1335)
                _stmt_stack[-1].append(value_1336)
                value_1337 = _Cell(value_1336)
                _stmt_stack[-1].append(value_1337)
                value_1338 = _Cell("length")
                _stmt_stack[-1].append(value_1338)
                value_1339 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1337, value_1338)
                _stmt_stack[-1].append(value_1339)
                value_1340 = _Cell(value_1339)
                _stmt_stack[-1].append(value_1340)
                value_1341 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1340)
                if value_1341:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_1342 = _Cell("Promise")
                                        _stmt_stack[-1].append(value_1342)
                                        value_1343 = _Cell(True)
                                        _stmt_stack[-1].append(value_1343)
                                        value_1344 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1342, value_1343)
                                        _stmt_stack[-1].append(value_1344)
                                        local_t2p_l4913_ab1385467d_1344 = value_1344
                                        _roots.scopes[-1].append(local_t2p_l4913_ab1385467d_1344)
                                    with _roots.heap.statement_context:
                                        value_1346 = local_t2p_l4913_ab1385467d_1344
                                        value_1347 = _Cell(value_1346)
                                        _stmt_stack[-1].append(value_1347)
                                        value_1348 = "all"
                                        value_1349 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1348,))
                                        _stmt_stack[-1].append(value_1349)
                                        value_1350 = _Cell(value_1349)
                                        _stmt_stack[-1].append(value_1350)
                                        value_1351 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1347, value_1350)
                                        _stmt_stack[-1].append(value_1351)
                                        local_t2p_l4914_f53def28e6_1351 = value_1351
                                        _roots.scopes[-1].append(local_t2p_l4914_f53def28e6_1351)
                                    with _roots.heap.statement_context:
                                        value_1353 = local_t2p_l4913_ab1385467d_1344
                                        value_1354 = _Cell(value_1353)
                                        _stmt_stack[-1].append(value_1354)
                                        value_1355 = local_t2p_l4914_f53def28e6_1351
                                        value_1356 = _Cell(value_1355)
                                        _stmt_stack[-1].append(value_1356)
                                        value_1357 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1354, value_1356)
                                        _stmt_stack[-1].append(value_1357)
                                        local_t2p_l4915_b924f9fb8c_1357 = value_1357
                                        _roots.scopes[-1].append(local_t2p_l4915_b924f9fb8c_1357)
                                    value_1359 = local_t2p_l4915_b924f9fb8c_1357
                                    value_1360 = _Cell(value_1359)
                                    _stmt_stack[-1].append(value_1360)
                                    value_1361 = local_t2p_l4913_ab1385467d_1344
                                    value_1362 = _Cell(value_1361)
                                    _stmt_stack[-1].append(value_1362)
                                    value_1363 = local_t2p_l4914_f53def28e6_1351
                                    value_1364 = _Cell(value_1363)
                                    _stmt_stack[-1].append(value_1364)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_1365 = local_t2p_l4810_888f0ee412_16.get()
                                            _stmt_stack[-1].append(value_1365)
                                            value_1366 = _Cell(value_1365)
                                            _stmt_stack[-1].append(value_1366)
                                            value_1367 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1366)
                                            _stmt_stack[-1].append(value_1367)
                                            value_1368 = _Cell(value_1367)
                                            _stmt_stack[-1].append(value_1368)
                                            value_1369 = _roots.keep(_Vector([value_1368], 1))
                                            local_t2p_l4916_5739ba14f0_1369 = _roots.bind(_Cell(value_1369))
                                        value_1371 = _roots.keep(local_t2p_l4916_5739ba14f0_1369)
                                        value_1372 = value_1371
                                    value_1373 = _Cell(value_1372)
                                    _stmt_stack[-1].append(value_1373)
                                    value_1374 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1360, value_1362, value_1364, value_1373)
                                    _stmt_stack[-1].append(value_1374)
                                    value_1375 = value_1374
                                local_t2p_l4917_4b6bc69a6f_1375 = value_1375
                                _roots.scopes[-1].append(local_t2p_l4917_4b6bc69a6f_1375)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1377 = local_t2p_l4917_4b6bc69a6f_1375
                                value_1378 = _Cell(value_1377)
                                _stmt_stack[-1].append(value_1378)
                                value_1379 = "then"
                                value_1380 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1379,))
                                _stmt_stack[-1].append(value_1380)
                                value_1381 = _Cell(value_1380)
                                _stmt_stack[-1].append(value_1381)
                                value_1382 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1378, value_1381)
                                _stmt_stack[-1].append(value_1382)
                                local_t2p_l4918_7209c12fe7_1382 = value_1382
                                _roots.scopes[-1].append(local_t2p_l4918_7209c12fe7_1382)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1384 = local_t2p_l4917_4b6bc69a6f_1375
                                value_1385 = _Cell(value_1384)
                                _stmt_stack[-1].append(value_1385)
                                value_1386 = local_t2p_l4918_7209c12fe7_1382
                                value_1387 = _Cell(value_1386)
                                _stmt_stack[-1].append(value_1387)
                                value_1388 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1385, value_1387)
                                _stmt_stack[-1].append(value_1388)
                                local_t2p_l4919_98bdd9a77e_1388 = value_1388
                                _roots.scopes[-1].append(local_t2p_l4919_98bdd9a77e_1388)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1390 = local_t2p_l4919_98bdd9a77e_1388
                            value_1391 = _Cell(value_1390)
                            _stmt_stack[-1].append(value_1391)
                            value_1392 = local_t2p_l4917_4b6bc69a6f_1375
                            value_1393 = _Cell(value_1392)
                            _stmt_stack[-1].append(value_1393)
                            value_1394 = local_t2p_l4918_7209c12fe7_1382
                            value_1395 = _Cell(value_1394)
                            _stmt_stack[-1].append(value_1395)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_1396 = _Cell("")
                                    _stmt_stack[-1].append(value_1396)
                                    value_1397 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_1397)
                                    value_1398 = _Cell("() => handleTupleResults(itemResults, payload, items, input, optoutStart)")
                                    _stmt_stack[-1].append(value_1398)
                                    value_1399 = _Cell(False)
                                    _stmt_stack[-1].append(value_1399)
                                    value_1400 = _Cell(True)
                                    _stmt_stack[-1].append(value_1400)
                                    value_1401 = local_t2p_l4802_f77a654dd1_2.get()
                                    _stmt_stack[-1].append(value_1401)
                                    value_1402 = _Cell(value_1401)
                                    _stmt_stack[-1].append(value_1402)
                                    value_1403 = local_t2p_l4807_1e3c2d6e07_7.get()
                                    _stmt_stack[-1].append(value_1403)
                                    value_1404 = _Cell(value_1403)
                                    _stmt_stack[-1].append(value_1404)
                                    value_1405 = local_t2p_l4809_ce2337ba59_12.get()
                                    _stmt_stack[-1].append(value_1405)
                                    value_1406 = _Cell(value_1405)
                                    _stmt_stack[-1].append(value_1406)
                                    value_1407 = local_t2p_l4812_2db8a31342_24
                                    value_1408 = _Cell(value_1407)
                                    _stmt_stack[-1].append(value_1408)
                                    value_1409 = local_t2p_l4813_582b9bc6e8_28.get()
                                    _stmt_stack[-1].append(value_1409)
                                    value_1410 = _Cell(value_1409)
                                    _stmt_stack[-1].append(value_1410)
                                    def value_1411(capture0, capture1, capture2, capture3, capture4):
                                        def invoke(argument5, argument6, argument7, argument8):
                                            return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_eeec083e0d(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                        def clone():
                                            value_1412 = capture0.get()
                                            value_1413 = _Cell(value_1412)
                                            value_1414 = capture1.get()
                                            value_1415 = _storage._copy_e18b50ad06c684(value_1414, True)
                                            value_1416 = _Cell(value_1415)
                                            value_1417 = capture2.get()
                                            value_1418 = _Cell(value_1417)
                                            value_1419 = capture3.get()
                                            value_1420 = _Cell(value_1419)
                                            value_1421 = capture4.get()
                                            value_1422 = _Cell(value_1421)
                                            return value_1411(value_1413, value_1416, value_1418, value_1420, value_1422)
                                        return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_eeec083e0d, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_eeec083e0d), (state, capture0, capture1, capture2, capture3, capture4,))
                                    value_1423 = _roots.keep(value_1411(value_1402, value_1404, value_1406, value_1408, value_1410))
                                    value_1424 = _Cell(value_1423)
                                    _stmt_stack[-1].append(value_1424)
                                    value_1425 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1396, value_1397, value_1398, value_1399, value_1400, value_1424)
                                    _stmt_stack[-1].append(value_1425)
                                    value_1426 = _Cell(value_1425)
                                    _stmt_stack[-1].append(value_1426)
                                    value_1427 = _roots.keep(_Vector([value_1426], 1))
                                    local_t2p_l4920_b3bca4ccce_1427 = _roots.bind(_Cell(value_1427))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1429 = _roots.keep(local_t2p_l4920_b3bca4ccce_1427)
                                value_1430 = value_1429
                            value_1431 = _Cell(value_1430)
                            _stmt_stack[-1].append(value_1431)
                            value_1432 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1391, value_1393, value_1395, value_1431)
                            _stmt_stack[-1].append(value_1432)
                            value_1433 = value_1432
                        raise _Return(value_1433)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_1434 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:65356")
                _stmt_stack[-1].append(value_1434)
                value_1435 = _Cell("handleTupleResults")
                _stmt_stack[-1].append(value_1435)
                value_1436 = _Cell(5.0)
                _stmt_stack[-1].append(value_1436)
                value_1437 = _Cell("function handleTupleResults(itemResults, final, items, input, optoutStart) {\n    // Walk results in order. Mirror $ZodObject's swallow-on-absent-optional rule, but only after `optoutStart`: the first index where the output tuple tail can be absent.\n    for (let i = 0; i < items.length; i++) {\n        const r = itemResults[i];\n        const isPresent = i < input.length;\n        // The array analog of `handlePropertyResult`'s absent-key early return: the middle rung permits absence without supplying anything in its place, so the tail truncates here instead of materializing whatever the item made of `undefined`.\n        if (!isPresent && i >= optoutStart && items[i]._zod.optin === \"optional\") {\n            final.value.length = i;\n            break;\n        }\n        if (r.issues.length) {\n            if (!isPresent && i >= optoutStart) {\n                final.value.length = i;\n                break;\n            }\n            final.issues.push(...util.prefixIssues(i, r.issues));\n        }\n        final.value[i] = r.value;\n    }\n    // Drop trailing slots that produced `undefined` for absent input\n    // (the array analog of an absent optional key on an object). The\n    // `i >= input.length` floor is critical: an explicit `undefined`\n    // *inside* the input must be preserved even when the schema is\n    // optional-out (e.g. `z.string().or(z.undefined())` accepting an\n    // explicit undefined value).\n    for (let i = final.value.length - 1; i >= input.length; i--) {\n        if (items[i]._zod.optout === \"optional\" && final.value[i] === undefined) {\n            final.value.length = i;\n        }\n        else {\n            break;\n        }\n    }\n    return final;\n}")
                _stmt_stack[-1].append(value_1437)
                value_1438 = _Cell(True)
                _stmt_stack[-1].append(value_1438)
                value_1439 = _Cell(True)
                _stmt_stack[-1].append(value_1439)
                def value_1440():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_283f719fca(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1440()
                    return _Function(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_283f719fca, invoke, clone, state._function_code(unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_283f719fca), (state, ))
                value_1441 = _roots.keep(value_1440())
                value_1442 = _Cell(value_1441)
                _stmt_stack[-1].append(value_1442)
                value_1443 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1434, value_1435, value_1436, value_1437, value_1438, value_1439, value_1442)
                _stmt_stack[-1].append(value_1443)
                value_1444 = _Cell(value_1443)
                _stmt_stack[-1].append(value_1444)
                value_1445 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1445)
                value_1446 = _Cell(value_1445)
                _stmt_stack[-1].append(value_1446)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1447 = local_t2p_l4813_582b9bc6e8_28.get()
                        _stmt_stack[-1].append(value_1447)
                        value_1448 = _Cell(value_1447)
                        _stmt_stack[-1].append(value_1448)
                        value_1449 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1448)
                        _stmt_stack[-1].append(value_1449)
                        value_1450 = _Cell(value_1449)
                        _stmt_stack[-1].append(value_1450)
                        value_1451 = local_t2p_l4807_1e3c2d6e07_7.get()
                        _stmt_stack[-1].append(value_1451)
                        value_1452 = _Cell(value_1451)
                        _stmt_stack[-1].append(value_1452)
                        value_1453 = local_t2p_l4802_f77a654dd1_2.get()
                        _stmt_stack[-1].append(value_1453)
                        value_1454 = _Cell(value_1453)
                        _stmt_stack[-1].append(value_1454)
                        value_1455 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1454)
                        _stmt_stack[-1].append(value_1455)
                        value_1456 = _Cell(value_1455)
                        _stmt_stack[-1].append(value_1456)
                        value_1457 = local_t2p_l4809_ce2337ba59_12.get()
                        _stmt_stack[-1].append(value_1457)
                        value_1458 = _Cell(value_1457)
                        _stmt_stack[-1].append(value_1458)
                        value_1459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1458)
                        _stmt_stack[-1].append(value_1459)
                        value_1460 = _Cell(value_1459)
                        _stmt_stack[-1].append(value_1460)
                        value_1461 = local_t2p_l4812_2db8a31342_24
                        value_1462 = _Cell(value_1461)
                        _stmt_stack[-1].append(value_1462)
                        value_1463 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1462)
                        _stmt_stack[-1].append(value_1463)
                        value_1464 = _Cell(value_1463)
                        _stmt_stack[-1].append(value_1464)
                        value_1465 = _roots.keep(_Vector([value_1450, value_1452, value_1456, value_1460, value_1464], 5))
                        local_t2p_l4921_9e6c43678c_1465 = _roots.bind(_Cell(value_1465))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1467 = _roots.keep(local_t2p_l4921_9e6c43678c_1465)
                    value_1468 = value_1467
                value_1469 = _Cell(value_1468)
                _stmt_stack[-1].append(value_1469)
                value_1470 = _Cell("handleTupleResults")
                _stmt_stack[-1].append(value_1470)
                value_1471 = _Cell(True)
                _stmt_stack[-1].append(value_1471)
                value_1472 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1444, value_1446, value_1469, value_1470, value_1471)
                _stmt_stack[-1].append(value_1472)
                raise _Return(value_1472)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1473)
                raise _Return(value_1473)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_dd6ec63ad7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_dd6ec63ad7(state, local_t2p_l4966_bc6da5f79b_0, local_t2p_l4967_c9baa8336f_1, local_t2p_l4968_ba26ea756f_2, local_t2p_l4969_2122209352_3, local_t2p_l4970_786444dcdf_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_dd6ec63ad7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd6ec63ad7, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd6ec63ad7:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_dd6ec63ad7 = True
    with state._heap.frame(state, (local_t2p_l4966_bc6da5f79b_0, local_t2p_l4967_c9baa8336f_1, local_t2p_l4968_ba26ea756f_2, local_t2p_l4969_2122209352_3, local_t2p_l4970_786444dcdf_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4966_bc6da5f79b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4970_786444dcdf_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4967_c9baa8336f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4968_ba26ea756f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l4970_786444dcdf_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_cc32fbde1d(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fb384e0a75 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fb384e0a75(state, local_t2p_l4971_656114e1e7_0, local_t2p_l4972_9678b4c25b_1, local_t2p_l4973_5ac391e602_2, local_t2p_l4974_010eda32a1_3, local_t2p_l4975_9bd5e57b26_4, local_t2p_l4976_74bafde528_5, local_t2p_l4977_b5e66d4efe_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb384e0a75"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb384e0a75, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb384e0a75:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb384e0a75 = True
    with state._heap.frame(state, (local_t2p_l4971_656114e1e7_0, local_t2p_l4972_9678b4c25b_1, local_t2p_l4973_5ac391e602_2, local_t2p_l4974_010eda32a1_3, local_t2p_l4975_9bd5e57b26_4, local_t2p_l4976_74bafde528_5, local_t2p_l4977_b5e66d4efe_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l4977_b5e66d4efe_6.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("issues")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("length")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_15)
                if value_16:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l4971_656114e1e7_0.get()
                                _stmt_stack[-1].append(value_17)
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell("issues")
                                _stmt_stack[-1].append(value_19)
                                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                                _stmt_stack[-1].append(value_20)
                                local_t2p_l4978_6295989631_20 = value_20
                                _roots.scopes[-1].append(local_t2p_l4978_6295989631_20)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l4978_6295989631_20
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = "push"
                                value_25 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_24,))
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_23, value_26)
                                _stmt_stack[-1].append(value_27)
                                local_t2p_l4979_41f5800dbe_27 = value_27
                                _roots.scopes[-1].append(local_t2p_l4979_41f5800dbe_27)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l4978_6295989631_20
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = local_t2p_l4979_41f5800dbe_27
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_30, value_32)
                                _stmt_stack[-1].append(value_33)
                                local_t2p_l4980_1dcee79976_33 = value_33
                                _roots.scopes[-1].append(local_t2p_l4980_1dcee79976_33)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_35 = local_t2p_l4980_1dcee79976_33
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = local_t2p_l4978_6295989631_20
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = local_t2p_l4979_41f5800dbe_27
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            with _roots.heap.scope_context:
                                try:
                                    value_41 = _Vector([], 0)
                                    local_t2p_l4981_9c05299ddb_41 = _roots.bind(_Cell(value_41))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_43 = _roots.keep(local_t2p_l4981_9c05299ddb_41)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_45 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                            _stmt_stack[-1].append(value_45)
                                            value_46 = _Cell(value_45)
                                            _stmt_stack[-1].append(value_46)
                                            value_47 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_46)
                                            _stmt_stack[-1].append(value_47)
                                            local_t2p_l4982_347124378a_47 = value_47
                                            _roots.scopes[-1].append(local_t2p_l4982_347124378a_47)
                                        with _roots.heap.statement_context:
                                            value_49 = local_t2p_l4982_347124378a_47
                                            value_50 = _Cell(value_49)
                                            _stmt_stack[-1].append(value_50)
                                            value_51 = "prefixIssues"
                                            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                                            _stmt_stack[-1].append(value_52)
                                            value_53 = _Cell(value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                                            _stmt_stack[-1].append(value_54)
                                            local_t2p_l4983_71f7452db8_54 = value_54
                                            _roots.scopes[-1].append(local_t2p_l4983_71f7452db8_54)
                                        with _roots.heap.statement_context:
                                            value_56 = local_t2p_l4982_347124378a_47
                                            value_57 = _Cell(value_56)
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = local_t2p_l4983_71f7452db8_54
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                                            _stmt_stack[-1].append(value_60)
                                            local_t2p_l4984_0ab21c1248_60 = value_60
                                            _roots.scopes[-1].append(local_t2p_l4984_0ab21c1248_60)
                                        value_62 = local_t2p_l4984_0ab21c1248_60
                                        value_63 = _Cell(value_62)
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = local_t2p_l4982_347124378a_47
                                        value_65 = _Cell(value_64)
                                        _stmt_stack[-1].append(value_65)
                                        value_66 = local_t2p_l4983_71f7452db8_54
                                        value_67 = _Cell(value_66)
                                        _stmt_stack[-1].append(value_67)
                                        def value_68():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_69 = local_t2p_l4972_9678b4c25b_1.get()
                                                    _stmt_stack[-1].append(value_69)
                                                    value_70 = _Cell(value_69)
                                                    _stmt_stack[-1].append(value_70)
                                                    value_71 = local_t2p_l4977_b5e66d4efe_6.get()
                                                    _stmt_stack[-1].append(value_71)
                                                    value_72 = _Cell(value_71)
                                                    _stmt_stack[-1].append(value_72)
                                                    value_73 = _Cell("issues")
                                                    _stmt_stack[-1].append(value_73)
                                                    value_74 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_72, value_73)
                                                    _stmt_stack[-1].append(value_74)
                                                    value_75 = _Cell(value_74)
                                                    _stmt_stack[-1].append(value_75)
                                                    value_76 = _roots.keep(_Vector([value_70, value_75], 2))
                                                    local_t2p_l4985_8f5132e604_76 = _roots.bind(_Cell(value_76))
                                                value_78 = _roots.keep(local_t2p_l4985_8f5132e604_76)
                                                value_79 = value_78
                                            return value_79
                                        value_80 = _roots.keep(value_68())
                                        value_81 = _Cell(value_80)
                                        _stmt_stack[-1].append(value_81)
                                        value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_81)
                                        _stmt_stack[-1].append(value_82)
                                        value_83 = value_82
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_44, value_84)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = _roots.keep(local_t2p_l4981_9c05299ddb_41)
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_36, value_38, value_40, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l4971_656114e1e7_0.get()
                        _stmt_stack[-1].append(value_91)
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell("value")
                        _stmt_stack[-1].append(value_93)
                        value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                        _stmt_stack[-1].append(value_94)
                        local_t2p_l4986_fbf36d5d91_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l4986_fbf36d5d91_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l4973_5ac391e602_2.get()
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l4987_a4d42c3c58_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l4987_a4d42c3c58_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                            value_100 = local_t2p_l4977_b5e66d4efe_6.get()
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell("value")
                            _stmt_stack[-1].append(value_102)
                            value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                            _stmt_stack[-1].append(value_103)
                            local_t2p_l4988_b2b8d4f60c_103 = value_103
                            _roots.scopes[-1].append(local_t2p_l4988_b2b8d4f60c_103)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_105 = local_t2p_l4986_fbf36d5d91_94
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = local_t2p_l4987_a4d42c3c58_98
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = local_t2p_l4988_b2b8d4f60c_103
                            value_110 = _Cell(value_109)
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(True)
                            _stmt_stack[-1].append(value_111)
                            value_112 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_106, value_108, value_110, value_111)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_113 = local_t2p_l4988_b2b8d4f60c_103
                        value_114 = value_113
                    value_115 = _roots.keep(value_114)
            except (_Return, _Thrown) as _stmt_error:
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
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_116)
                return value_116
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015(state, local_t2p_l5506_32c0210d3b_0, local_t2p_l5507_cf90cf6cdb_1, local_t2p_l5508_0fffe16620_2, local_t2p_l5509_4b942ad0aa_3, local_t2p_l5510_8afe4e2060_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ca9c465015 = True
    with state._heap.frame(state, (local_t2p_l5506_32c0210d3b_0, local_t2p_l5507_cf90cf6cdb_1, local_t2p_l5508_0fffe16620_2, local_t2p_l5509_4b942ad0aa_3, local_t2p_l5510_8afe4e2060_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5506_32c0210d3b_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5510_8afe4e2060_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5507_cf90cf6cdb_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5508_0fffe16620_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5510_8afe4e2060_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_285a190291(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_56496636fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_56496636fe(state, local_t2p_l5779_a8eb3df5f1_0, local_t2p_l5780_339b2fce7b_1, local_t2p_l5781_97d3b22cc4_2, local_t2p_l5782_86cbfb1548_3, local_t2p_l5783_2a9f0d302c_4, local_t2p_l5784_520a529128_5, local_t2p_l5785_aaefc605e5_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_56496636fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_56496636fe, unit_267b7e6535c3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_56496636fe:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_56496636fe = True
    with state._heap.frame(state, (local_t2p_l5779_a8eb3df5f1_0, local_t2p_l5780_339b2fce7b_1, local_t2p_l5781_97d3b22cc4_2, local_t2p_l5782_86cbfb1548_3, local_t2p_l5783_2a9f0d302c_4, local_t2p_l5784_520a529128_5, local_t2p_l5785_aaefc605e5_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5779_a8eb3df5f1_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5780_339b2fce7b_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5781_97d3b22cc4_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5785_aaefc605e5_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5782_86cbfb1548_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5783_2a9f0d302c_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5785_aaefc605e5_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5785_aaefc605e5_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_b47f3ac26c(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2374cb30f6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2374cb30f6(state, local_t2p_l5807_70b5e5f237_0, local_t2p_l5808_d091d1a10d_1, local_t2p_l5809_523c2c4fd5_2, local_t2p_l5810_546a61dca2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2374cb30f6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2374cb30f6, unit_b2f09dbb9d56, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2374cb30f6:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_8 as unit_b2f09dbb9d56
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2374cb30f6 = True
    with state._heap.frame(state, (local_t2p_l5807_70b5e5f237_0, local_t2p_l5808_d091d1a10d_1, local_t2p_l5809_523c2c4fd5_2, local_t2p_l5810_546a61dca2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5810_546a61dca2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5807_70b5e5f237_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5808_d091d1a10d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5810_546a61dca2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5810_546a61dca2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_b2f09dbb9d56.fn____npm_cache_packages_e149b34141797f1bdf_f1e2e21d87(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e9c275ef10 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e9c275ef10(state, local_t2p_l5840_022cf891bf_0, local_t2p_l5841_318bec945d_1, local_t2p_l5842_43230ad2f1_2, local_t2p_l5843_02872cac8e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e9c275ef10"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9c275ef10, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9c275ef10:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e9c275ef10 = True
    with state._heap.frame(state, (local_t2p_l5840_022cf891bf_0, local_t2p_l5841_318bec945d_1, local_t2p_l5842_43230ad2f1_2, local_t2p_l5843_02872cac8e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5843_02872cac8e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5840_022cf891bf_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5841_318bec945d_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5843_02872cac8e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5843_02872cac8e_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_513d508f60(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9a892aef1b = False
def fn____npm_cache_packages_e149b34141797f1bdf_9a892aef1b(state, local_t2p_l5852_90da4a19df_0, local_t2p_l5853_3fe70db058_1, local_t2p_l5854_27ab5dedd6_2, local_t2p_l5855_fb4901e170_3, local_t2p_l5856_0dba86c790_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9a892aef1b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a892aef1b, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a892aef1b:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9a892aef1b = True
    with state._heap.frame(state, (local_t2p_l5852_90da4a19df_0, local_t2p_l5853_3fe70db058_1, local_t2p_l5854_27ab5dedd6_2, local_t2p_l5855_fb4901e170_3, local_t2p_l5856_0dba86c790_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5852_90da4a19df_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5856_0dba86c790_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5853_3fe70db058_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5854_27ab5dedd6_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5856_0dba86c790_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_9d0241f7e9(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763 = False
def fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763(state, local_t2p_l5946_8680263b58_0, local_t2p_l5947_e9eead24cb_1, local_t2p_l5948_e11606c75f_2, local_t2p_l5949_8ab123a1c5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_382f4f5763 = True
    with state._heap.frame(state, (local_t2p_l5946_8680263b58_0, local_t2p_l5947_e9eead24cb_1, local_t2p_l5948_e11606c75f_2, local_t2p_l5949_8ab123a1c5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5947_e9eead24cb_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l5949_8ab123a1c5_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l5946_8680263b58_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l5949_8ab123a1c5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5949_8ab123a1c5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_4ed811a823(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_55a33076fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_55a33076fe(state, local_t2p_l6587_075d050cd2_0, local_t2p_l6588_818978047c_1, local_t2p_l6589_f318f09800_2, local_t2p_l6590_94472228ee_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55a33076fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55a33076fe, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55a33076fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55a33076fe = True
    with state._heap.frame(state, (local_t2p_l6587_075d050cd2_0, local_t2p_l6588_818978047c_1, local_t2p_l6589_f318f09800_2, local_t2p_l6590_94472228ee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6590_94472228ee_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6587_075d050cd2_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6588_818978047c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6590_94472228ee_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_ee37f52546(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_89698371b2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_89698371b2(state, local_t2p_l6603_6a3c30d62e_0, local_t2p_l6604_535c4ad1ca_1, local_t2p_l6605_5e0f8fdbf0_2, local_t2p_l6606_aa83c08f5a_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_89698371b2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_89698371b2, unit_c5fed1039dd5, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_89698371b2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_89698371b2 = True
    with state._heap.frame(state, (local_t2p_l6603_6a3c30d62e_0, local_t2p_l6604_535c4ad1ca_1, local_t2p_l6605_5e0f8fdbf0_2, local_t2p_l6606_aa83c08f5a_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6606_aa83c08f5a_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6603_6a3c30d62e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6604_535c4ad1ca_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6606_aa83c08f5a_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_53fe3fa056(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5161889578 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5161889578(state, local_t2p_l6704_46f5013c8e_0, local_t2p_l6705_a9ea99bc5f_1, local_t2p_l6706_dc4cecd325_2, local_t2p_l6707_4efd147c80_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5161889578"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5161889578, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5161889578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5161889578 = True
    with state._heap.frame(state, (local_t2p_l6704_46f5013c8e_0, local_t2p_l6705_a9ea99bc5f_1, local_t2p_l6706_dc4cecd325_2, local_t2p_l6707_4efd147c80_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6707_4efd147c80_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6704_46f5013c8e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6705_a9ea99bc5f_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6707_4efd147c80_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_cc3159f5a1(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5bf4391227 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5bf4391227(state, local_t2p_l6831_ce62b7d49a_0, local_t2p_l6832_5570d807cd_1, local_t2p_l6833_e4e0868792_2, local_t2p_l6834_27c2f6f4a2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5bf4391227"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5bf4391227, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5bf4391227:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5bf4391227 = True
    with state._heap.frame(state, (local_t2p_l6831_ce62b7d49a_0, local_t2p_l6832_5570d807cd_1, local_t2p_l6833_e4e0868792_2, local_t2p_l6834_27c2f6f4a2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6834_27c2f6f4a2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6831_ce62b7d49a_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6832_5570d807cd_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6834_27c2f6f4a2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6834_27c2f6f4a2_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_4b5de2d278(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_73d1b5114d = False
def fn____npm_cache_packages_e149b34141797f1bdf_73d1b5114d(state, local_t2p_l6854_977c4b5eed_0, local_t2p_l6855_b4459d1b30_1, local_t2p_l6856_5c000134b8_2, local_t2p_l6857_6be4b83921_3, local_t2p_l6858_75ef1eec5f_4, local_t2p_l6859_30f5a11ef5_5, local_t2p_l6860_ff414e7be3_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_73d1b5114d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_73d1b5114d, unit_232313f05355, unit_31a6101285ef, unit_8bbb157562b1, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_73d1b5114d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_73d1b5114d = True
    with state._heap.frame(state, (local_t2p_l6854_977c4b5eed_0, local_t2p_l6855_b4459d1b30_1, local_t2p_l6856_5c000134b8_2, local_t2p_l6857_6be4b83921_3, local_t2p_l6858_75ef1eec5f_4, local_t2p_l6859_30f5a11ef5_5, local_t2p_l6860_ff414e7be3_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:96243")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("handleCodecTxResult")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(4.0)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("function handleCodecTxResult(left, value, nextSchema, ctx) {\n    // Check if transform added any issues\n    if (left.issues.length) {\n        left.aborted = true;\n        return left;\n    }\n    return nextSchema._zod.run({ value, issues: left.issues }, ctx);\n}")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(True)
                _stmt_stack[-1].append(value_13)
                def value_14():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_14()
                    return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_562fccd71d), (state, ))
                value_15 = _roots.keep(value_14())
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_8, value_9, value_10, value_11, value_12, value_13, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l6854_977c4b5eed_0.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l6860_ff414e7be3_6.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l6855_b4459d1b30_1.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell("in")
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = _Cell(value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = local_t2p_l6856_5c000134b8_2.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _roots.keep(_Vector([value_22, value_24, value_29, value_31], 4))
                        local_t2p_l6861_ae56a6d3d8_32 = _roots.bind(_Cell(value_32))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l6861_ae56a6d3d8_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("handleCodecTxResult")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_18, value_20, value_36, value_37, value_38)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eddc7fa8db = False
def fn____npm_cache_packages_e149b34141797f1bdf_eddc7fa8db(state, local_t2p_l6886_24d78009fb_0, local_t2p_l6887_730c0214f9_1, local_t2p_l6888_b91ea132c7_2, local_t2p_l6889_9ec9d5742e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eddc7fa8db"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eddc7fa8db, unit_4232b63ffcb1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eddc7fa8db:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eddc7fa8db = True
    with state._heap.frame(state, (local_t2p_l6886_24d78009fb_0, local_t2p_l6887_730c0214f9_1, local_t2p_l6888_b91ea132c7_2, local_t2p_l6889_9ec9d5742e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6889_9ec9d5742e_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6886_24d78009fb_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6887_730c0214f9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6889_9ec9d5742e_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_313b7f37b9(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3da0a9694d = False
def fn____npm_cache_packages_e149b34141797f1bdf_3da0a9694d(state, local_t2p_l7012_c2e11f42b1_0, local_t2p_l7013_42177df12b_1, local_t2p_l7014_0ddd8e5a9e_2, local_t2p_l7015_fb205841fa_3, local_t2p_l7016_a0af89e712_4, local_t2p_l7017_7b6c1bac02_5, local_t2p_l7018_44291ea16a_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3da0a9694d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3da0a9694d, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3da0a9694d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3da0a9694d = True
    with state._heap.frame(state, (local_t2p_l7012_c2e11f42b1_0, local_t2p_l7013_42177df12b_1, local_t2p_l7014_0ddd8e5a9e_2, local_t2p_l7015_fb205841fa_3, local_t2p_l7016_a0af89e712_4, local_t2p_l7017_7b6c1bac02_5, local_t2p_l7018_44291ea16a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l7017_7b6c1bac02_5.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("value")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_12)
                value_14 = value_13
                value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = "string"
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_16, value_19)
                value_21 = not (value_20)
                value_22 = value_21
                value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_22,))
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                if value_25:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_26 = local_t2p_l7017_7b6c1bac02_5.get()
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell(value_26)
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell("issues")
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_27, value_28)
                                _stmt_stack[-1].append(value_29)
                                local_t2p_l7019_17b051795f_29 = value_29
                                _roots.scopes[-1].append(local_t2p_l7019_17b051795f_29)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_31 = local_t2p_l7019_17b051795f_29
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = "push"
                                value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_32, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l7020_3180f588ba_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l7020_3180f588ba_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l7019_17b051795f_29
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = local_t2p_l7020_3180f588ba_36
                                value_41 = _Cell(value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_39, value_41)
                                _stmt_stack[-1].append(value_42)
                                local_t2p_l7021_d45d7ccd21_42 = value_42
                                _roots.scopes[-1].append(local_t2p_l7021_d45d7ccd21_42)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_44 = local_t2p_l7021_d45d7ccd21_42
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = local_t2p_l7019_17b051795f_29
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = local_t2p_l7020_3180f588ba_36
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_50 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_50)
                                            local_t2p_l7022_8c46d2a7df_50 = value_50
                                            _roots.scopes[-1].append(local_t2p_l7022_8c46d2a7df_50)
                                        with _roots.heap.statement_context:
                                            value_52 = local_t2p_l7022_8c46d2a7df_50
                                            value_53 = _Cell(value_52)
                                            _stmt_stack[-1].append(value_53)
                                            value_54 = _Cell("input")
                                            _stmt_stack[-1].append(value_54)
                                            value_55 = local_t2p_l7017_7b6c1bac02_5.get()
                                            _stmt_stack[-1].append(value_55)
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = _Cell("value")
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                                            _stmt_stack[-1].append(value_58)
                                            value_59 = _Cell(value_58)
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_53, value_54, value_59)
                                        with _roots.heap.statement_context:
                                            value_61 = local_t2p_l7022_8c46d2a7df_50
                                            value_62 = _Cell(value_61)
                                            _stmt_stack[-1].append(value_62)
                                            value_63 = _Cell("inst")
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = local_t2p_l7012_c2e11f42b1_0.get()
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = _Cell(value_64)
                                            _stmt_stack[-1].append(value_65)
                                            value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_62, value_63, value_65)
                                        with _roots.heap.statement_context:
                                            value_67 = local_t2p_l7022_8c46d2a7df_50
                                            value_68 = _Cell(value_67)
                                            _stmt_stack[-1].append(value_68)
                                            value_69 = _Cell("expected")
                                            _stmt_stack[-1].append(value_69)
                                            value_70 = "string"
                                            value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = _Cell(value_71)
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_68, value_69, value_72)
                                        with _roots.heap.statement_context:
                                            value_74 = local_t2p_l7022_8c46d2a7df_50
                                            value_75 = _Cell(value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell("code")
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = "invalid_type"
                                            value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_77,))
                                            _stmt_stack[-1].append(value_78)
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_75, value_76, value_79)
                                        value_81 = local_t2p_l7022_8c46d2a7df_50
                                        value_82 = value_81
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _roots.keep(_Vector([value_83], 1))
                                    local_t2p_l7023_e300ee62bc_84 = _roots.bind(_Cell(value_84))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_86 = _roots.keep(local_t2p_l7023_e300ee62bc_84)
                                value_87 = value_86
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_45, value_47, value_49, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = value_89
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_91 = local_t2p_l7017_7b6c1bac02_5.get()
                        _roots.operands[0].append(value_91)
                        return value_91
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
                        value_92 = local_t2p_l7012_c2e11f42b1_0.get()
                        _stmt_stack[-1].append(value_92)
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("_zod")
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_93, value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = _Cell(value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = _Cell("pattern")
                        _stmt_stack[-1].append(value_97)
                        value_98 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_96, value_97)
                        _stmt_stack[-1].append(value_98)
                        local_t2p_l7024_f6ecba527a_98 = value_98
                        _roots.scopes[-1].append(local_t2p_l7024_f6ecba527a_98)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_100 = "lastIndex"
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                        local_t2p_l7025_1f2ca035b4_101 = value_101
                        _roots.scopes[-1].append(local_t2p_l7025_1f2ca035b4_101)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_103 = 0.0
                            value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_103,))
                            local_t2p_l7026_a406908421_104 = value_104
                            _roots.scopes[-1].append(local_t2p_l7026_a406908421_104)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_106 = local_t2p_l7024_f6ecba527a_98
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = local_t2p_l7025_1f2ca035b4_101
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = local_t2p_l7026_a406908421_104
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(True)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_107, value_109, value_111, value_112)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_114 = local_t2p_l7026_a406908421_104
                        value_115 = value_114
                    value_116 = _roots.keep(value_115)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_117 = local_t2p_l7012_c2e11f42b1_0.get()
                        _stmt_stack[-1].append(value_117)
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell("_zod")
                        _stmt_stack[-1].append(value_119)
                        value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell("pattern")
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                        _stmt_stack[-1].append(value_123)
                        local_t2p_l7027_6cb12894df_123 = value_123
                        _roots.scopes[-1].append(local_t2p_l7027_6cb12894df_123)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_125 = local_t2p_l7027_6cb12894df_123
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = "test"
                        value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                        _stmt_stack[-1].append(value_128)
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_126, value_129)
                        _stmt_stack[-1].append(value_130)
                        local_t2p_l7028_9a9bf47ce7_130 = value_130
                        _roots.scopes[-1].append(local_t2p_l7028_9a9bf47ce7_130)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_132 = local_t2p_l7027_6cb12894df_123
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = local_t2p_l7028_9a9bf47ce7_130
                        value_135 = _Cell(value_134)
                        _stmt_stack[-1].append(value_135)
                        value_136 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_133, value_135)
                        _stmt_stack[-1].append(value_136)
                        local_t2p_l7029_35f0fbf362_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l7029_35f0fbf362_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_138 = local_t2p_l7029_35f0fbf362_136
                    value_139 = _Cell(value_138)
                    _stmt_stack[-1].append(value_139)
                    value_140 = local_t2p_l7027_6cb12894df_123
                    value_141 = _Cell(value_140)
                    _stmt_stack[-1].append(value_141)
                    value_142 = local_t2p_l7028_9a9bf47ce7_130
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_144 = local_t2p_l7017_7b6c1bac02_5.get()
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell("value")
                            _stmt_stack[-1].append(value_146)
                            value_147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_145, value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _roots.keep(_Vector([value_148], 1))
                            local_t2p_l7030_e1fce23696_149 = _roots.bind(_Cell(value_149))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = _roots.keep(local_t2p_l7030_e1fce23696_149)
                        value_152 = value_151
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_139, value_141, value_143, value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = value_154
                value_156 = _Cell(value_155)
                _stmt_stack[-1].append(value_156)
                value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_156)
                value_158 = not (value_157)
                value_159 = value_158
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_159,))
                _stmt_stack[-1].append(value_160)
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_161)
                if value_162:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_163 = local_t2p_l7017_7b6c1bac02_5.get()
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = _Cell("issues")
                                _stmt_stack[-1].append(value_165)
                                value_166 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_164, value_165)
                                _stmt_stack[-1].append(value_166)
                                local_t2p_l7031_1480188109_166 = value_166
                                _roots.scopes[-1].append(local_t2p_l7031_1480188109_166)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_168 = local_t2p_l7031_1480188109_166
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = "push"
                                value_171 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_170,))
                                _stmt_stack[-1].append(value_171)
                                value_172 = _Cell(value_171)
                                _stmt_stack[-1].append(value_172)
                                value_173 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_169, value_172)
                                _stmt_stack[-1].append(value_173)
                                local_t2p_l7032_85101f8b8a_173 = value_173
                                _roots.scopes[-1].append(local_t2p_l7032_85101f8b8a_173)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_175 = local_t2p_l7031_1480188109_166
                                value_176 = _Cell(value_175)
                                _stmt_stack[-1].append(value_176)
                                value_177 = local_t2p_l7032_85101f8b8a_173
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_176, value_178)
                                _stmt_stack[-1].append(value_179)
                                local_t2p_l7033_14fa6fe9fb_179 = value_179
                                _roots.scopes[-1].append(local_t2p_l7033_14fa6fe9fb_179)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_181 = local_t2p_l7033_14fa6fe9fb_179
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = local_t2p_l7031_1480188109_166
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l7032_85101f8b8a_173
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            with _roots.heap.scope_context:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_187 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_187)
                                            local_t2p_l7034_4f7d2418db_187 = value_187
                                            _roots.scopes[-1].append(local_t2p_l7034_4f7d2418db_187)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_189 = local_t2p_l7034_4f7d2418db_187
                                            value_190 = _Cell(value_189)
                                            _stmt_stack[-1].append(value_190)
                                            value_191 = _Cell("input")
                                            _stmt_stack[-1].append(value_191)
                                            value_192 = local_t2p_l7017_7b6c1bac02_5.get()
                                            _stmt_stack[-1].append(value_192)
                                            value_193 = _Cell(value_192)
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = _Cell("value")
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_193, value_194)
                                            _stmt_stack[-1].append(value_195)
                                            value_196 = _Cell(value_195)
                                            _stmt_stack[-1].append(value_196)
                                            value_197 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_190, value_191, value_196)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_198 = local_t2p_l7034_4f7d2418db_187
                                            value_199 = _Cell(value_198)
                                            _stmt_stack[-1].append(value_199)
                                            value_200 = _Cell("inst")
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = local_t2p_l7012_c2e11f42b1_0.get()
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = _Cell(value_201)
                                            _stmt_stack[-1].append(value_202)
                                            value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_199, value_200, value_202)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_204 = local_t2p_l7034_4f7d2418db_187
                                            value_205 = _Cell(value_204)
                                            _stmt_stack[-1].append(value_205)
                                            value_206 = _Cell("code")
                                            _stmt_stack[-1].append(value_206)
                                            value_207 = "invalid_format"
                                            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = _Cell(value_208)
                                            _stmt_stack[-1].append(value_209)
                                            value_210 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_205, value_206, value_209)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_211 = local_t2p_l7034_4f7d2418db_187
                                            value_212 = _Cell(value_211)
                                            _stmt_stack[-1].append(value_212)
                                            value_213 = _Cell("format")
                                            _stmt_stack[-1].append(value_213)
                                            def value_214():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_215 = local_t2p_l7013_42177df12b_1.get()
                                                        _stmt_stack[-1].append(value_215)
                                                        value_216 = _Cell(value_215)
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = _Cell("format")
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_216, value_217)
                                                        _stmt_stack[-1].append(value_218)
                                                        local_t2p_l7035_783021d3e4_218 = value_218
                                                        _roots.scopes[-1].append(local_t2p_l7035_783021d3e4_218)
                                                    value_220 = local_t2p_l7035_783021d3e4_218
                                                    value_221 = value_220.tag
                                                    value_222 = value_221 == 0
                                                    value_223 = value_222
                                                    if not value_222:
                                                        value_224 = local_t2p_l7035_783021d3e4_218
                                                        value_225 = value_224.tag
                                                        value_226 = value_225 == 1
                                                        value_223 = value_226
                                                    if value_223:
                                                        value_228 = "template_literal"
                                                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                                                        _stmt_stack[-1].append(value_229)
                                                        value_227 = value_229
                                                    else:
                                                        value_230 = local_t2p_l7035_783021d3e4_218
                                                        value_227 = value_230
                                                    value_231 = _roots.keep(value_227)
                                                return value_231
                                            value_232 = _roots.keep(value_214())
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_212, value_213, value_233)
                                        _stmt_stack.append([])
                                        try:
                                            value_235 = local_t2p_l7034_4f7d2418db_187
                                            value_236 = _Cell(value_235)
                                            _stmt_stack[-1].append(value_236)
                                            value_237 = _Cell("pattern")
                                            _stmt_stack[-1].append(value_237)
                                            value_238 = local_t2p_l7012_c2e11f42b1_0.get()
                                            _stmt_stack[-1].append(value_238)
                                            value_239 = _Cell(value_238)
                                            _stmt_stack[-1].append(value_239)
                                            value_240 = _Cell("_zod")
                                            _stmt_stack[-1].append(value_240)
                                            value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                                            _stmt_stack[-1].append(value_241)
                                            value_242 = _Cell(value_241)
                                            _stmt_stack[-1].append(value_242)
                                            value_243 = _Cell("pattern")
                                            _stmt_stack[-1].append(value_243)
                                            value_244 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_242, value_243)
                                            _stmt_stack[-1].append(value_244)
                                            value_245 = _Cell(value_244)
                                            _stmt_stack[-1].append(value_245)
                                            value_246 = _Cell("source")
                                            _stmt_stack[-1].append(value_246)
                                            value_247 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_245, value_246)
                                            _stmt_stack[-1].append(value_247)
                                            value_248 = _Cell(value_247)
                                            _stmt_stack[-1].append(value_248)
                                            value_249 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_236, value_237, value_248)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_250 = local_t2p_l7034_4f7d2418db_187
                                        value_251 = value_250
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _roots.keep(_Vector([value_252], 1))
                                    local_t2p_l7036_f7d5d4f63b_253 = _roots.bind(_Cell(value_253))
                                value_255 = _roots.keep(local_t2p_l7036_f7d5d4f63b_253)
                                value_256 = value_255
                            value_257 = _Cell(value_256)
                            _stmt_stack[-1].append(value_257)
                            value_258 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_182, value_184, value_186, value_257)
                            _stmt_stack[-1].append(value_258)
                            value_259 = value_258
                    try:
                        value_260 = local_t2p_l7017_7b6c1bac02_5.get()
                        _roots.operands[0].append(value_260)
                        return value_260
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            try:
                value_261 = local_t2p_l7017_7b6c1bac02_5.get()
                _roots.operands[0].append(value_261)
                return value_261
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_262)
                return value_262
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_49e4124bb2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_49e4124bb2(state, local_t2p_l7167_923515021c_0, local_t2p_l7168_647df12488_1, local_t2p_l7169_0fdde1d347_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_49e4124bb2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e4124bb2, unit_31bab27ef392, unit_a28d0c353178, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e4124bb2:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_49e4124bb2 = True
    with state._heap.frame(state, (local_t2p_l7167_923515021c_0, local_t2p_l7168_647df12488_1, local_t2p_l7169_0fdde1d347_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7169_0fdde1d347_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = local_t2p_l7167_923515021c_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("_def")
                _stmt_stack[-1].append(value_8)
                value_9 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("output")
                _stmt_stack[-1].append(value_11)
                value_12 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7169_0fdde1d347_2.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7167_923515021c_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l7168_647df12488_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                def value_21(capture0, capture1):
                    def invoke(argument2):
                        return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_9dd6f56dfa(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_22 = capture0.get()
                        value_23 = _storage._copy_e18b50ad06c684(value_22, True)
                        value_24 = _Cell(value_23)
                        value_25 = capture1.get()
                        value_26 = _storage._copy_e18b50ad06c684(value_25, True)
                        value_27 = _Cell(value_26)
                        return value_21(value_24, value_27)
                    return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_9dd6f56dfa, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_9dd6f56dfa), (state, capture0, capture1,))
                value_28 = _roots.keep(value_21(value_18, value_20))
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_29)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52(state, local_t2p_l7189_cc60dafece_0, local_t2p_l7190_ecf5ead273_1, local_t2p_l7191_f959b14cb8_2) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52, unit_232313f05355, unit_5f1acd6a945c, unit_6b0841f9b1e1, unit_a28d0c353178, unit_ac73ed8aef22, unit_b46ff0af19d6, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import parse_3bee6becd9 as unit_b46ff0af19d6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_92eb59fd52 = True
    with state._heap.frame(state, (local_t2p_l7189_cc60dafece_0, local_t2p_l7190_ecf5ead273_1, local_t2p_l7191_f959b14cb8_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = local_t2p_l7191_f959b14cb8_2.get()
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_06a3969473.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_9)
                value_10 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_7, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l7189_cc60dafece_0.get()
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell("_def")
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell("input")
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l7191_f959b14cb8_2.get()
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell("args_103002")
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncRead_7238____71252ce387(state, value_23, value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _roots.keep(_Vector([value_21, value_26], 2))
                        local_t2p_l7192_c034bb5975_27 = _roots.bind(_Cell(value_27))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_29 = _roots.keep(local_t2p_l7192_c034bb5975_27)
                    value_30 = value_29
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("parseAsync")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_11, value_13, value_31, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_5, value_35)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_37 = local_t2p_l7191_f959b14cb8_2.get()
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = local_t2p_l7189_cc60dafece_0.get()
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l7190_ecf5ead273_1.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                def value_43(capture0, capture1):
                    def invoke(argument2):
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_b23528228e(state, capture0, capture1, _Cell(argument2))
                    def clone():
                        value_44 = capture0.get()
                        value_45 = _storage._copy_e18b50ad06c684(value_44, True)
                        value_46 = _Cell(value_45)
                        value_47 = capture1.get()
                        value_48 = _storage._copy_e18b50ad06c684(value_47, True)
                        value_49 = _Cell(value_48)
                        return value_43(value_46, value_49)
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_b23528228e, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_b23528228e), (state, capture0, capture1,))
                value_50 = _roots.keep(value_43(value_40, value_42))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_38, value_51)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_27626dfb3f = False
def fn____npm_cache_packages_e149b34141797f1bdf_27626dfb3f(state, local_t2p_l7447_2715c73919_0, local_t2p_l7448_557152ab7f_1, local_t2p_l7449_7755ebefec_2, local_t2p_l7450_d42bf9bcdd_3, local_t2p_l7451_91bf4d0743_4, local_t2p_l7452_663e6689e6_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_27626dfb3f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_27626dfb3f, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_27626dfb3f:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_27626dfb3f = True
    with state._heap.frame(state, (local_t2p_l7447_2715c73919_0, local_t2p_l7448_557152ab7f_1, local_t2p_l7449_7755ebefec_2, local_t2p_l7450_d42bf9bcdd_3, local_t2p_l7451_91bf4d0743_4, local_t2p_l7452_663e6689e6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("inner")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7453_cba9a47d44_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7453_cba9a47d44_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7453_cba9a47d44_9
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l7447_2715c73919_0.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("_zod")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("innerType")
                _stmt_stack[-1].append(value_18)
                value_19 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_22 = local_t2p_l7453_cba9a47d44_9
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell("_zod")
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                        _stmt_stack[-1].append(value_27)
                        local_t2p_l7454_231733d3f2_27 = value_27
                        _roots.scopes[-1].append(local_t2p_l7454_231733d3f2_27)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_29 = local_t2p_l7454_231733d3f2_27
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = "run"
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_30, value_33)
                        _stmt_stack[-1].append(value_34)
                        local_t2p_l7455_42fb9f4f7a_34 = value_34
                        _roots.scopes[-1].append(local_t2p_l7455_42fb9f4f7a_34)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l7454_231733d3f2_27
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = local_t2p_l7455_42fb9f4f7a_34
                        value_39 = _Cell(value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_37, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l7456_eaf9096689_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l7456_eaf9096689_40)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_42 = local_t2p_l7456_eaf9096689_40
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l7454_231733d3f2_27
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = local_t2p_l7455_42fb9f4f7a_34
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    with _roots.heap.scope_context:
                        try:
                            value_48 = local_t2p_l7451_91bf4d0743_4.get()
                            value_49 = _Cell(value_48)
                            value_50 = local_t2p_l7452_663e6689e6_5.get()
                            value_51 = _Cell(value_50)
                            value_52 = _Vector([value_49, value_51], 2)
                            local_t2p_l7457_070e103d41_52 = _roots.bind(_Cell(value_52))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_54 = _roots.keep(local_t2p_l7457_070e103d41_52)
                        value_55 = value_54
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_43, value_45, value_47, value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = value_57
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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
                value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_59)
                return value_59
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f7969912b6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f7969912b6(state, local_t2p_l7527_18a293ab03_0, local_t2p_l7528_754334cf55_1, local_t2p_l7529_1f0f71b7c8_2, local_t2p_l7530_978633f8ad_3, local_t2p_l7531_c40569b22b_4, local_t2p_l7532_97cddaf76d_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f7969912b6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7969912b6, unit_232313f05355, unit_4d89f1d7a209, unit_51fda80c043a, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_af5bb352bec5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7969912b6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f7969912b6 = True
    with state._heap.frame(state, (local_t2p_l7527_18a293ab03_0, local_t2p_l7528_754334cf55_1, local_t2p_l7529_1f0f71b7c8_2, local_t2p_l7530_978633f8ad_3, local_t2p_l7531_c40569b22b_4, local_t2p_l7532_97cddaf76d_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("input")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7533_c85469dd63_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7533_c85469dd63_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("r")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l7534_d2f04731a0_13 = value_13
                _roots.scopes[-1].append(local_t2p_l7534_d2f04731a0_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l7533_c85469dd63_9
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l7532_97cddaf76d_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell("value")
                _stmt_stack[-1].append(value_19)
                value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_23 = local_t2p_l7534_d2f04731a0_13
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                with _roots.heap.scope_context:
                    try:
                        value_25 = local_t2p_l7528_754334cf55_1.get()
                        local_t2p_l7535_87d6ff9dd5_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l7535_87d6ff9dd5_25)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_27 = local_t2p_l7535_87d6ff9dd5_25
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "fn"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        local_t2p_l7536_fc5bcfc55d_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l7536_fc5bcfc55d_32)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l7535_87d6ff9dd5_25
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = local_t2p_l7536_fc5bcfc55d_32
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_35, value_37)
                        _stmt_stack[-1].append(value_38)
                        local_t2p_l7537_c09366467d_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l7537_c09366467d_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l7537_c09366467d_38
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = local_t2p_l7535_87d6ff9dd5_25
                    value_43 = _Cell(value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = local_t2p_l7536_fc5bcfc55d_32
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_46 = local_t2p_l7533_c85469dd63_9
                            value_47 = _Cell(value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _roots.keep(_Vector([value_49], 1))
                            local_t2p_l7538_09068f222c_50 = _roots.bind(_Cell(value_50))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_52 = _roots.keep(local_t2p_l7538_09068f222c_50)
                        value_53 = value_52
                    value_54 = _Cell(value_53)
                    _stmt_stack[-1].append(value_54)
                    value_55 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_41, value_43, value_45, value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = value_55
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_24, value_57)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_59 = local_t2p_l7534_d2f04731a0_13
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell("Promise")
                _stmt_stack[-1].append(value_63)
                value_64 = _Cell(True)
                _stmt_stack[-1].append(value_64)
                value_65 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_63, value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_62, value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l7534_d2f04731a0_13
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                                _stmt_stack[-1].append(value_74)
                                local_t2p_l7539_26cf548643_74 = value_74
                                _roots.scopes[-1].append(local_t2p_l7539_26cf548643_74)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_76 = local_t2p_l7539_26cf548643_74
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = "then"
                                value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                                _stmt_stack[-1].append(value_79)
                                value_80 = _Cell(value_79)
                                _stmt_stack[-1].append(value_80)
                                value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_77, value_80)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l7540_d264b35c9f_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l7540_d264b35c9f_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l7539_26cf548643_74
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = local_t2p_l7540_d264b35c9f_81
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_84, value_86)
                                _stmt_stack[-1].append(value_87)
                                local_t2p_l7541_f78df1d9e1_87 = value_87
                                _roots.scopes[-1].append(local_t2p_l7541_f78df1d9e1_87)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_89 = local_t2p_l7541_f78df1d9e1_87
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = local_t2p_l7539_26cf548643_74
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = local_t2p_l7540_d264b35c9f_81
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_95 = _Cell("")
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell(1.0)
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = _Cell("(r) => handleRefineResult(r, payload, input, inst)")
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(False)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = _Cell(True)
                                    _stmt_stack[-1].append(value_99)
                                    value_100 = local_t2p_l7527_18a293ab03_0.get()
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell(value_100)
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = local_t2p_l7532_97cddaf76d_5.get()
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = local_t2p_l7533_c85469dd63_9
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    def value_106(capture0, capture1, capture2):
                                        def invoke(argument3, argument4, argument5, argument6):
                                            return unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7eabc21fc5(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                        def clone():
                                            value_107 = capture0.get()
                                            value_108 = _storage._copy_e18b50ad06c684(value_107, True)
                                            value_109 = _Cell(value_108)
                                            value_110 = capture1.get()
                                            value_111 = _storage._copy_e18b50ad06c684(value_110, True)
                                            value_112 = _Cell(value_111)
                                            value_113 = capture2.get()
                                            value_114 = _Cell(value_113)
                                            return value_106(value_109, value_112, value_114)
                                        return _Function(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7eabc21fc5, invoke, clone, state._function_code(unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_7eabc21fc5), (state, capture0, capture1, capture2,))
                                    value_115 = _roots.keep(value_106(value_101, value_103, value_105))
                                    value_116 = _Cell(value_115)
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_95, value_96, value_97, value_98, value_99, value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell(value_117)
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = _roots.keep(_Vector([value_118], 1))
                                    local_t2p_l7542_620dc9c033_119 = _roots.bind(_Cell(value_119))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_121 = _roots.keep(local_t2p_l7542_620dc9c033_119)
                                value_122 = value_121
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_90, value_92, value_94, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = value_124
                        _roots.operands[0].append(value_125)
                        return value_125
                    except (_Return, _Thrown) as _stmt_error:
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
                value_126 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:106745")
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell("handleRefineResult")
                _stmt_stack[-1].append(value_127)
                value_128 = _Cell(4.0)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("function handleRefineResult(result, payload, input, inst) {\n    if (!result) {\n        const _iss = {\n            code: \"custom\",\n            input,\n            inst, // incorporates params.error into issue reporting\n            path: [...(inst._zod.def.path ?? [])], // incorporates params.error into issue reporting\n            continue: !inst._zod.def.abort,\n            // params: inst._zod.def.params,\n        };\n        if (inst._zod.def.params)\n            _iss.params = inst._zod.def.params;\n        payload.issues.push(util.issue(_iss));\n    }\n}")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(True)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell(True)
                _stmt_stack[-1].append(value_131)
                def value_132():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7700038f89(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_132()
                    return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7700038f89, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_7700038f89), (state, ))
                value_133 = _roots.keep(value_132())
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_126, value_127, value_128, value_129, value_130, value_131, value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_139 = local_t2p_l7534_d2f04731a0_13
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = local_t2p_l7532_97cddaf76d_5.get()
                        _stmt_stack[-1].append(value_143)
                        value_144 = _Cell(value_143)
                        _stmt_stack[-1].append(value_144)
                        value_145 = local_t2p_l7533_c85469dd63_9
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = local_t2p_l7527_18a293ab03_0.get()
                        _stmt_stack[-1].append(value_149)
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = _roots.keep(_Vector([value_142, value_144, value_148, value_150], 4))
                        local_t2p_l7543_de44112b3a_151 = _roots.bind(_Cell(value_151))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_153 = _roots.keep(local_t2p_l7543_de44112b3a_151)
                    value_154 = value_153
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = _Cell("handleRefineResult")
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(True)
                _stmt_stack[-1].append(value_157)
                value_158 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_136, value_138, value_155, value_156, value_157)
                _stmt_stack[-1].append(value_158)
            except (_Return, _Thrown) as _stmt_error:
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
                value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_159)
                return value_159
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_160)
                return value_160
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ea75905f3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c2e5dc51a4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_575a7cf6ff.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce = False
def fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f44e849dce = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_7f836f6f65.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9c90579ae2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_8401a3292d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c0da2375c2 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_bc7f6279b8.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21 = False
def fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_00b9d57c21 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_060d1c596f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3bc23cd10a = False
def fn____npm_cache_packages_e149b34141797f1bdf_3bc23cd10a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3bc23cd10a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bc23cd10a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bc23cd10a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3bc23cd10a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodIPv4")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_da918c7add = False
def fn____npm_cache_packages_e149b34141797f1bdf_da918c7add(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da918c7add"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da918c7add, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da918c7add:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da918c7add = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("CC_SANITIZE")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ed7a60fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_d3ed7a60fe(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d3ed7a60fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ed7a60fe, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ed7a60fe:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3ed7a60fe = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodAny")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_954f5550e0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_954f5550e0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_954f5550e0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_954f5550e0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_954f5550e0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_954f5550e0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("NO_SYMBOL_KEYS")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_adc0f691ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_adc0f691ff(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_adc0f691ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_adc0f691ff, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_adc0f691ff:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_adc0f691ff = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodSet")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4508b08968 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4508b08968(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4508b08968"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4508b08968, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4508b08968:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4508b08968 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodExactOptional")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e71060fde3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e71060fde3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e71060fde3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71060fde3, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71060fde3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e71060fde3 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodPreprocess")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7410e2da2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7410e2da2(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7410e2da2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7410e2da2, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7410e2da2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7410e2da2 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodFunction")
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
