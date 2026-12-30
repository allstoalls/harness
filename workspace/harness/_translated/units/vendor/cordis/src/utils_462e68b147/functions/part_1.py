# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68 = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68(state, local_t2p_l500_93817ce5d7_0, local_t2p_l501_1fb8749e80_1, local_t2p_l502_99e128b1e4_2, local_t2p_l503_ed16e6bea3_3, local_t2p_l504_6040cb87d3_4, local_t2p_l505_c54c4e8bce_5, local_t2p_l506_edb8dfdf9f_6, local_t2p_l507_974132fc1e_7):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68, unit_232313f05355, unit_51fda80c043a, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_4901___ef68ab5c68 = True
    with state._heap.frame(state, (local_t2p_l500_93817ce5d7_0, local_t2p_l501_1fb8749e80_1, local_t2p_l502_99e128b1e4_2, local_t2p_l503_ed16e6bea3_3, local_t2p_l504_6040cb87d3_4, local_t2p_l505_c54c4e8bce_5, local_t2p_l506_edb8dfdf9f_6, local_t2p_l507_974132fc1e_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_9 = local_t2p_l500_93817ce5d7_0.get()
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l505_c54c4e8bce_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsIn_395481____1ba714026b(state, value_10, value_12)
                        value_14 = value_13
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l508_c00033ee7a_15 = value_15
                        _roots.scopes[-1].append(local_t2p_l508_c00033ee7a_15)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = local_t2p_l508_c00033ee7a_15
                    value_18 = _Cell(value_17)
                    _stmt_stack[-1].append(value_18)
                    value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                    if value_19:
                        value_21 = local_t2p_l505_c54c4e8bce_5.get()
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = "constructor"
                        value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_22, value_25)
                        value_27 = not (value_26)
                        value_28 = value_27
                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_28,))
                        _stmt_stack[-1].append(value_29)
                        value_20 = value_29
                    else:
                        value_30 = local_t2p_l508_c00033ee7a_15
                        value_20 = value_30
                    value_31 = _roots.keep(value_20)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                if value_33:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_34 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell(True)
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l509_30ff9f5cf5_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l509_30ff9f5cf5_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_38 = local_t2p_l509_30ff9f5cf5_36
                                value_39 = _Cell(value_38)
                                _stmt_stack[-1].append(value_39)
                                value_40 = "set"
                                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_39, value_42)
                                _stmt_stack[-1].append(value_43)
                                local_t2p_l510_f728cb540b_43 = value_43
                                _roots.scopes[-1].append(local_t2p_l510_f728cb540b_43)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_45 = local_t2p_l509_30ff9f5cf5_36
                                value_46 = _Cell(value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = local_t2p_l510_f728cb540b_43
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_46, value_48)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l511_fda375da5f_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l511_fda375da5f_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_51 = local_t2p_l511_fda375da5f_49
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = local_t2p_l509_30ff9f5cf5_36
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = local_t2p_l510_f728cb540b_43
                            value_56 = _Cell(value_55)
                            _stmt_stack[-1].append(value_56)
                            with _roots.heap.scope_context:
                                try:
                                    value_57 = local_t2p_l500_93817ce5d7_0.get()
                                    value_58 = _Cell(value_57)
                                    value_59 = local_t2p_l505_c54c4e8bce_5.get()
                                    value_60 = _Cell(value_59)
                                    value_61 = local_t2p_l506_edb8dfdf9f_6.get()
                                    value_62 = _Cell(value_61)
                                    value_63 = local_t2p_l507_974132fc1e_7.get()
                                    value_64 = _Cell(value_63)
                                    value_65 = _Vector([value_58, value_60, value_62, value_64], 4)
                                    local_t2p_l512_06d1e42187_65 = _roots.bind(_Cell(value_65))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_67 = _roots.keep(local_t2p_l512_06d1e42187_65)
                                value_68 = value_67
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_52, value_54, value_56, value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = value_70
                        _roots.operands[0].append(value_71)
                        return value_71
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_72)
                        value_73 = _Cell(True)
                        _stmt_stack[-1].append(value_73)
                        value_74 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_72, value_73)
                        _stmt_stack[-1].append(value_74)
                        local_t2p_l513_e75f8ec5d5_74 = value_74
                        _roots.scopes[-1].append(local_t2p_l513_e75f8ec5d5_74)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_76 = local_t2p_l513_e75f8ec5d5_74
                        value_77 = _Cell(value_76)
                        _stmt_stack[-1].append(value_77)
                        value_78 = "set"
                        value_79 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_78,))
                        _stmt_stack[-1].append(value_79)
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        value_81 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_77, value_80)
                        _stmt_stack[-1].append(value_81)
                        local_t2p_l514_a1b60fd3d9_81 = value_81
                        _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_81)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_83 = local_t2p_l513_e75f8ec5d5_74
                        value_84 = _Cell(value_83)
                        _stmt_stack[-1].append(value_84)
                        value_85 = local_t2p_l514_a1b60fd3d9_81
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_84, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l515_5a7553e71f_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_89 = local_t2p_l515_5a7553e71f_87
                    value_90 = _Cell(value_89)
                    _stmt_stack[-1].append(value_90)
                    value_91 = local_t2p_l513_e75f8ec5d5_74
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l514_a1b60fd3d9_81
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    with _roots.heap.scope_context:
                        try:
                            value_95 = local_t2p_l504_6040cb87d3_4.get()
                            value_96 = _Cell(value_95)
                            value_97 = local_t2p_l505_c54c4e8bce_5.get()
                            value_98 = _Cell(value_97)
                            value_99 = local_t2p_l506_edb8dfdf9f_6.get()
                            value_100 = _Cell(value_99)
                            value_101 = local_t2p_l507_974132fc1e_7.get()
                            value_102 = _Cell(value_101)
                            value_103 = _Vector([value_96, value_98, value_100, value_102], 4)
                            local_t2p_l516_ae30b01bc5_103 = _roots.bind(_Cell(value_103))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_105 = _roots.keep(local_t2p_l516_ae30b01bc5_103)
                        value_106 = value_105
                    value_107 = _Cell(value_106)
                    _stmt_stack[-1].append(value_107)
                    value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_90, value_92, value_94, value_107)
                    _stmt_stack[-1].append(value_108)
                    value_109 = value_108
                _roots.operands[0].append(value_109)
                return value_109
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de = False
def fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de(state, local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3, local_t2p_l628_7e537a3793_4, local_t2p_l629_84820646ce_5, local_t2p_l630_3cf3c6f06c_6, local_t2p_l631_a651988f89_7, local_t2p_l632_8be0073996_8, local_t2p_l633_e0a42c7c9f_9):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de, unit_232313f05355, unit_2f7f16dcf2c4, unit_309c3ac679f3, unit_5b13a77dc822, unit_5b26a7a07153, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_b as unit_2f7f16dcf2c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_4 as unit_309c3ac679f3
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_c as unit_5b26a7a07153
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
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
        _linked_fn_vendor_cordis_src_utils_ts_t2p_fn_8053___4d87bfa3de = True
    with state._heap.frame(state, (local_t2p_l624_a8286437f2_0, local_t2p_l625_0c37b66775_1, local_t2p_l626_61cc1c48af_2, local_t2p_l627_ec02110cf1_3, local_t2p_l628_7e537a3793_4, local_t2p_l629_84820646ce_5, local_t2p_l630_3cf3c6f06c_6, local_t2p_l631_a651988f89_7, local_t2p_l632_8be0073996_8, local_t2p_l633_e0a42c7c9f_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("associated")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l634_a026369f9e_13 = value_13
                _roots.scopes[-1].append(local_t2p_l634_a026369f9e_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("shadow")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l635_82f0ee5a18_17 = value_17
                _roots.scopes[-1].append(local_t2p_l635_82f0ee5a18_17)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_19 = local_t2p_l631_a651988f89_7.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("symbols")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell("original")
                _stmt_stack[-1].append(value_26)
                value_27 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_20, value_28)
                value_30 = value_29
                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_30,))
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_32)
                if value_33:
                    try:
                        value_34 = False
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                        _roots.operands[0].append(value_35)
                        return value_35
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
                value_36 = local_t2p_l631_a651988f89_7.get()
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("symbols")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("caller")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_37, value_45)
                value_47 = value_46
                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_47,))
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    try:
                        value_51 = False
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_51,))
                        _roots.operands[0].append(value_52)
                        return value_52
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
                value_53 = local_t2p_l631_a651988f89_7.get()
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l625_0c37b66775_1.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("property")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_54, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                if value_64:
                    try:
                        value_65 = False
                        value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_65,))
                        _roots.operands[0].append(value_66)
                        return value_66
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
                value_67 = local_t2p_l631_a651988f89_7.get()
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_68)
                value_70 = value_69
                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                _stmt_stack[-1].append(value_71)
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = "symbol"
                value_74 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_73,))
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_72, value_75)
                value_77 = value_76
                value_78 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_77,))
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_81 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(True)
                                _stmt_stack[-1].append(value_82)
                                value_83 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_81, value_82)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l636_6650c94c34_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l636_6650c94c34_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l636_6650c94c34_83
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = "set"
                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                _stmt_stack[-1].append(value_88)
                                value_89 = _Cell(value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_86, value_89)
                                _stmt_stack[-1].append(value_90)
                                local_t2p_l637_47b830c661_90 = value_90
                                _roots.scopes[-1].append(local_t2p_l637_47b830c661_90)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_92 = local_t2p_l636_6650c94c34_83
                                value_93 = _Cell(value_92)
                                _stmt_stack[-1].append(value_93)
                                value_94 = local_t2p_l637_47b830c661_90
                                value_95 = _Cell(value_94)
                                _stmt_stack[-1].append(value_95)
                                value_96 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_93, value_95)
                                _stmt_stack[-1].append(value_96)
                                local_t2p_l638_6444e06f1d_96 = value_96
                                _roots.scopes[-1].append(local_t2p_l638_6444e06f1d_96)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_98 = local_t2p_l638_6444e06f1d_96
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = local_t2p_l636_6650c94c34_83
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = local_t2p_l637_47b830c661_90
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            with _roots.heap.scope_context:
                                try:
                                    value_104 = local_t2p_l630_3cf3c6f06c_6.get()
                                    value_105 = _Cell(value_104)
                                    value_106 = local_t2p_l631_a651988f89_7.get()
                                    value_107 = _Cell(value_106)
                                    value_108 = local_t2p_l632_8be0073996_8.get()
                                    value_109 = _Cell(value_108)
                                    value_110 = local_t2p_l633_e0a42c7c9f_9.get()
                                    value_111 = _Cell(value_110)
                                    value_112 = _Vector([value_105, value_107, value_109, value_111], 4)
                                    local_t2p_l639_d53044111a_112 = _roots.bind(_Cell(value_112))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_114 = _roots.keep(local_t2p_l639_d53044111a_112)
                                value_115 = value_114
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_99, value_101, value_103, value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = value_117
                        _roots.operands[0].append(value_118)
                        return value_118
                    except (_Return, _Thrown) as _stmt_error:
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
                value_119 = local_t2p_l634_a026369f9e_13
                value_120 = _Cell(value_119)
                _stmt_stack[-1].append(value_120)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_121 = local_t2p_l625_0c37b66775_1.get()
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("associate")
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                        _stmt_stack[-1].append(value_124)
                        local_t2p_l640_85f8367caa_124 = value_124
                        _roots.scopes[-1].append(local_t2p_l640_85f8367caa_124)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_126 = local_t2p_l640_85f8367caa_124
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_127)
                    if value_128:
                        value_130 = _Cell("vendor_cordis_src_utils_ts:11505")
                        _stmt_stack[-1].append(value_130)
                        value_131 = _Cell("normalizeServiceName")
                        _stmt_stack[-1].append(value_131)
                        value_132 = _Cell(1.0)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell("")
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell(True)
                        _stmt_stack[-1].append(value_134)
                        value_135 = _Cell(True)
                        _stmt_stack[-1].append(value_135)
                        def value_136():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_136()
                            return _Function(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c, invoke, clone, state._function_code(unit_5b26a7a07153.fn_vendor_cordis_src_utils_ts_t2p_call_vend_7452ad9f0c), (state, ))
                        value_137 = _roots.keep(value_136())
                        value_138 = _Cell(value_137)
                        _stmt_stack[-1].append(value_138)
                        value_139 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_130, value_131, value_132, value_133, value_134, value_135, value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_143 = ""
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell(value_144)
                                _stmt_stack[-1].append(value_145)
                                value_146 = local_t2p_l625_0c37b66775_1.get()
                                _stmt_stack[-1].append(value_146)
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell("associate")
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_147, value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_145, value_152)
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = ":"
                                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_155,))
                                _stmt_stack[-1].append(value_156)
                                value_157 = _Cell(value_156)
                                _stmt_stack[-1].append(value_157)
                                value_158 = local_t2p_l631_a651988f89_7.get()
                                _stmt_stack[-1].append(value_158)
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_159)
                                _stmt_stack[-1].append(value_160)
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = ""
                                value_163 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_162,))
                                _stmt_stack[-1].append(value_163)
                                value_164 = _Cell(value_163)
                                _stmt_stack[-1].append(value_164)
                                value_165 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_161, value_164)
                                _stmt_stack[-1].append(value_165)
                                value_166 = _Cell(value_165)
                                _stmt_stack[-1].append(value_166)
                                value_167 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_157, value_166)
                                _stmt_stack[-1].append(value_167)
                                value_168 = _Cell(value_167)
                                _stmt_stack[-1].append(value_168)
                                value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_154, value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = _Cell(value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _roots.keep(_Vector([value_170], 1))
                                local_t2p_l641_85da2fe7a1_171 = _roots.bind(_Cell(value_171))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_173 = _roots.keep(local_t2p_l641_85da2fe7a1_171)
                            value_174 = value_173
                        value_175 = _Cell(value_174)
                        _stmt_stack[-1].append(value_175)
                        value_176 = _Cell("normalizeServiceName")
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(True)
                        _stmt_stack[-1].append(value_177)
                        value_178 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_140, value_142, value_175, value_176, value_177)
                        _stmt_stack[-1].append(value_178)
                        value_129 = value_178
                    else:
                        value_179 = local_t2p_l640_85f8367caa_124
                        value_129 = value_179
                    value_180 = _roots.keep(value_129)
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_120, value_181)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_183 = local_t2p_l634_a026369f9e_13
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_184)
                        _stmt_stack[-1].append(value_185)
                        local_t2p_l642_998f1173c8_185 = value_185
                        _roots.scopes[-1].append(local_t2p_l642_998f1173c8_185)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_187 = local_t2p_l642_998f1173c8_185
                    value_188 = _Cell(value_187)
                    _stmt_stack[-1].append(value_188)
                    value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_188)
                    if value_189:
                        value_191 = local_t2p_l626_61cc1c48af_2.get()
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell(value_191)
                        _stmt_stack[-1].append(value_192)
                        value_193 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell("reflect")
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_194, value_195)
                        _stmt_stack[-1].append(value_196)
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("props")
                        _stmt_stack[-1].append(value_198)
                        value_199 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_197, value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = local_t2p_l634_a026369f9e_13
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_200, value_204)
                        _stmt_stack[-1].append(value_205)
                        value_190 = value_205
                    else:
                        value_206 = local_t2p_l642_998f1173c8_185
                        value_190 = value_206
                    value_207 = _roots.keep(value_190)
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_208)
                if value_209:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_210 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_210)
                                value_211 = _Cell(True)
                                _stmt_stack[-1].append(value_211)
                                value_212 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_210, value_211)
                                _stmt_stack[-1].append(value_212)
                                local_t2p_l643_9b82357b6d_212 = value_212
                                _roots.scopes[-1].append(local_t2p_l643_9b82357b6d_212)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_214 = local_t2p_l643_9b82357b6d_212
                                value_215 = _Cell(value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = "set"
                                value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                _stmt_stack[-1].append(value_217)
                                value_218 = _Cell(value_217)
                                _stmt_stack[-1].append(value_218)
                                value_219 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_215, value_218)
                                _stmt_stack[-1].append(value_219)
                                local_t2p_l644_1fb6468999_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l644_1fb6468999_219)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_221 = local_t2p_l643_9b82357b6d_212
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = local_t2p_l644_1fb6468999_219
                                value_224 = _Cell(value_223)
                                _stmt_stack[-1].append(value_224)
                                value_225 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_222, value_224)
                                _stmt_stack[-1].append(value_225)
                                local_t2p_l645_e74e9d1d11_225 = value_225
                                _roots.scopes[-1].append(local_t2p_l645_e74e9d1d11_225)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_227 = local_t2p_l645_e74e9d1d11_225
                            value_228 = _Cell(value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = local_t2p_l643_9b82357b6d_212
                            value_230 = _Cell(value_229)
                            _stmt_stack[-1].append(value_230)
                            value_231 = local_t2p_l644_1fb6468999_219
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_233 = local_t2p_l624_a8286437f2_0.get()
                                    _stmt_stack[-1].append(value_233)
                                    value_234 = _Cell(value_233)
                                    _stmt_stack[-1].append(value_234)
                                    value_235 = local_t2p_l634_a026369f9e_13
                                    value_236 = _Cell(value_235)
                                    _stmt_stack[-1].append(value_236)
                                    value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = _Cell(value_237)
                                    _stmt_stack[-1].append(value_238)
                                    value_239 = local_t2p_l632_8be0073996_8.get()
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(value_239)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = _Cell("vendor_cordis_src_utils_ts:5118")
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = _Cell(3.0)
                                    _stmt_stack[-1].append(value_243)
                                    value_244 = _Cell("")
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = _Cell(True)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell(True)
                                    _stmt_stack[-1].append(value_246)
                                    def value_247():
                                        def invoke(argument0, argument1, argument2, argument3):
                                            return unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                        def clone():
                                            return value_247()
                                        return _Function(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193, invoke, clone, state._function_code(unit_2f7f16dcf2c4.fn_vendor_cordis_src_utils_ts_t2p_call_vend_d536abc193), (state, ))
                                    value_248 = _roots.keep(value_247())
                                    value_249 = _Cell(value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_241, value_242, value_243, value_244, value_245, value_246, value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = _Cell(value_250)
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_254 = local_t2p_l624_a8286437f2_0.get()
                                            _stmt_stack[-1].append(value_254)
                                            value_255 = _Cell(value_254)
                                            _stmt_stack[-1].append(value_255)
                                            value_256 = state.global_vendor_cordis_src_utils_ts_symbols_1175__e726e0ec1a.get()
                                            _stmt_stack[-1].append(value_256)
                                            value_257 = _Cell(value_256)
                                            _stmt_stack[-1].append(value_257)
                                            value_258 = _Cell("symbols")
                                            _stmt_stack[-1].append(value_258)
                                            value_259 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_257, value_258)
                                            _stmt_stack[-1].append(value_259)
                                            value_260 = _Cell(value_259)
                                            _stmt_stack[-1].append(value_260)
                                            value_261 = _Cell("receiver")
                                            _stmt_stack[-1].append(value_261)
                                            value_262 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_260, value_261)
                                            _stmt_stack[-1].append(value_262)
                                            value_263 = _Cell(value_262)
                                            _stmt_stack[-1].append(value_263)
                                            value_264 = local_t2p_l633_e0a42c7c9f_9.get()
                                            _stmt_stack[-1].append(value_264)
                                            value_265 = _Cell(value_264)
                                            _stmt_stack[-1].append(value_265)
                                            value_266 = _roots.keep(_Vector([value_255, value_263, value_265], 3))
                                            local_t2p_l646_9f9576e58c_266 = _roots.bind(_Cell(value_266))
                                        value_268 = _roots.keep(local_t2p_l646_9f9576e58c_266)
                                        value_269 = value_268
                                    value_270 = _Cell(value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = _Cell("withProp")
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = _Cell(True)
                                    _stmt_stack[-1].append(value_272)
                                    value_273 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_251, value_253, value_270, value_271, value_272)
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = _roots.keep(_Vector([value_234, value_238, value_240, value_274], 4))
                                    local_t2p_l647_f7fab69391_275 = _roots.bind(_Cell(value_275))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_277 = _roots.keep(local_t2p_l647_f7fab69391_275)
                                value_278 = value_277
                            value_279 = _Cell(value_278)
                            _stmt_stack[-1].append(value_279)
                            value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_228, value_230, value_232, value_279)
                            _stmt_stack[-1].append(value_280)
                            value_281 = value_280
                        _roots.operands[0].append(value_281)
                        return value_281
                    except (_Return, _Thrown) as _stmt_error:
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
                value_282 = local_t2p_l635_82f0ee5a18_17
                value_283 = _Cell(value_282)
                _stmt_stack[-1].append(value_283)
                value_284 = _Cell("vendor_cordis_src_utils_ts:5305")
                _stmt_stack[-1].append(value_284)
                value_285 = _Cell("createShadow")
                _stmt_stack[-1].append(value_285)
                value_286 = _Cell(4.0)
                _stmt_stack[-1].append(value_286)
                value_287 = _Cell("")
                _stmt_stack[-1].append(value_287)
                value_288 = _Cell(True)
                _stmt_stack[-1].append(value_288)
                value_289 = _Cell(True)
                _stmt_stack[-1].append(value_289)
                def value_290():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_290()
                    return _Function(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536, invoke, clone, state._function_code(unit_309c3ac679f3.fn_vendor_cordis_src_utils_ts_t2p_call_vend_513858e536), (state, ))
                value_291 = _roots.keep(value_290())
                value_292 = _Cell(value_291)
                _stmt_stack[-1].append(value_292)
                value_293 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_284, value_285, value_286, value_287, value_288, value_289, value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = _Cell(value_293)
                _stmt_stack[-1].append(value_294)
                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_295)
                value_296 = _Cell(value_295)
                _stmt_stack[-1].append(value_296)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_297 = local_t2p_l626_61cc1c48af_2.get()
                        _stmt_stack[-1].append(value_297)
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = local_t2p_l630_3cf3c6f06c_6.get()
                        _stmt_stack[-1].append(value_301)
                        value_302 = _Cell(value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = local_t2p_l625_0c37b66775_1.get()
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell(value_303)
                        _stmt_stack[-1].append(value_304)
                        value_305 = _Cell("property")
                        _stmt_stack[-1].append(value_305)
                        value_306 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_304, value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = local_t2p_l633_e0a42c7c9f_9.get()
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = _roots.keep(_Vector([value_300, value_302, value_307, value_309], 4))
                        local_t2p_l648_ad779565a6_310 = _roots.bind(_Cell(value_310))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_312 = _roots.keep(local_t2p_l648_ad779565a6_310)
                    value_313 = value_312
                value_314 = _Cell(value_313)
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell("createShadow")
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell(True)
                _stmt_stack[-1].append(value_316)
                value_317 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_294, value_296, value_314, value_315, value_316)
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(value_317)
                _stmt_stack[-1].append(value_318)
                value_319 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_283, value_318)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_320 = _Cell("Reflect")
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(True)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_320, value_321)
                        _stmt_stack[-1].append(value_322)
                        local_t2p_l649_05842a0753_322 = value_322
                        _roots.scopes[-1].append(local_t2p_l649_05842a0753_322)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_324 = local_t2p_l649_05842a0753_322
                        value_325 = _Cell(value_324)
                        _stmt_stack[-1].append(value_325)
                        value_326 = "set"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_325, value_328)
                        _stmt_stack[-1].append(value_329)
                        local_t2p_l650_18d74559bc_329 = value_329
                        _roots.scopes[-1].append(local_t2p_l650_18d74559bc_329)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_331 = local_t2p_l649_05842a0753_322
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = local_t2p_l650_18d74559bc_329
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_332, value_334)
                        _stmt_stack[-1].append(value_335)
                        local_t2p_l651_34cfb1359f_335 = value_335
                        _roots.scopes[-1].append(local_t2p_l651_34cfb1359f_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_337 = local_t2p_l651_34cfb1359f_335
                    value_338 = _Cell(value_337)
                    _stmt_stack[-1].append(value_338)
                    value_339 = local_t2p_l649_05842a0753_322
                    value_340 = _Cell(value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = local_t2p_l650_18d74559bc_329
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_343 = local_t2p_l630_3cf3c6f06c_6.get()
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = local_t2p_l631_a651988f89_7.get()
                            _stmt_stack[-1].append(value_345)
                            value_346 = _Cell(value_345)
                            _stmt_stack[-1].append(value_346)
                            value_347 = local_t2p_l632_8be0073996_8.get()
                            _stmt_stack[-1].append(value_347)
                            value_348 = _Cell(value_347)
                            _stmt_stack[-1].append(value_348)
                            value_349 = local_t2p_l635_82f0ee5a18_17
                            value_350 = _Cell(value_349)
                            _stmt_stack[-1].append(value_350)
                            value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = _Cell(value_351)
                            _stmt_stack[-1].append(value_352)
                            value_353 = _roots.keep(_Vector([value_344, value_346, value_348, value_352], 4))
                            local_t2p_l652_5894f26a25_353 = _roots.bind(_Cell(value_353))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_355 = _roots.keep(local_t2p_l652_5894f26a25_353)
                        value_356 = value_355
                    value_357 = _Cell(value_356)
                    _stmt_stack[-1].append(value_357)
                    value_358 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_338, value_340, value_342, value_357)
                    _stmt_stack[-1].append(value_358)
                    value_359 = value_358
                _roots.operands[0].append(value_359)
                return value_359
            except (_Return, _Thrown) as _stmt_error:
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
                value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_360)
                return value_360
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048 = False
def fn_vendor_cordis_src_utils_ts__initializati_f51578e048(state) -> None:
    "Generated function: fn_vendor_cordis_src_utils_ts__initializati_f51578e048"
    global _linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048, unit_5b13a77dc822, unit_5f1acd6a945c, unit_6411b0b63bec, unit_647b88bc90c4, unit_80b983c76c91, unit_d8d0bbb06088, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048:
        from harness._translated.units.vendor.cordis.src import utils_462e68b147 as unit_5b13a77dc822
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_f as unit_6411b0b63bec
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_e as unit_647b88bc90c4
        from harness._translated.units.vendor.cordis.src.utils_462e68b147.functions import part_7 as unit_80b983c76c91
        from pcc_node_runtime.runtime.units.runtime_source import node_module_location_1bca433dce as unit_d8d0bbb06088
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts__initializati_f51578e048 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d(state)
                    def clone():
                        return value_3()
                    return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_de_d533be645d), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816(state)
                    def clone():
                        return value_6()
                    return _Function(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816, invoke, clone, state._function_code(unit_6411b0b63bec.fn_vendor_cordis_src_utils_ts_t2p_module_bo_301c657816), (state, ))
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
                value_10 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd(state)
                    def clone():
                        return value_12()
                    return _Function(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd, invoke, clone, state._function_code(unit_647b88bc90c4.fn_vendor_cordis_src_utils_ts_t2p_module_ex_6479615cfd), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1(state)
                    def clone():
                        return value_15()
                    return _Function(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1, invoke, clone, state._function_code(unit_80b983c76c91.fn_vendor_cordis_src_utils_ts_t2p_module_im_97d1a71ab1), (state, ))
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
                value_19 = state.global_vendor_cordis_src_utils_ts_t2p_module_re_41c0cdd69f.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell("vendor/cordis/src/utils.ts")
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

_linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca = False
def fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca(state):
    "Generated function: fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca"
    global _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca, unit_fa6768f26563
    if not _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cordis_src_utils_ts_t2p_module_re_e1e400bdca = True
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
