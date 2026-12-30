# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_4eb831e294(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f6b615f6a73_s7432705f7377697463685f627265616b5f32323838"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_4eb831e294._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_4eb831e294(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5c8fa4c6fc.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: { unit: \"სიმბოლო\", verb: \"უნდა შეიცავდეს\" },\n        file: { unit: \"ბაიტი\", verb: \"უნდა შეიცავდეს\" },\n        array: { unit: \"ელემენტი\", verb: \"უნდა შეიცავდეს\" },\n        set: { unit: \"ელემენტი\", verb: \"უნდა შეიცავდეს\" },\n        map: { unit: \"ელემენტი\", verb: \"უნდა შეიცავდეს\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"შეყვანა\",\n        email: \"ელ-ფოსტის მისამართი\",\n        url: \"URL\",\n        emoji: \"ემოჯი\",\n        uuid: \"UUID\",\n        uuidv4: \"UUIDv4\",\n        uuidv6: \"UUIDv6\",\n        nanoid: \"nanoid\",\n        guid: \"GUID\",\n        cuid: \"cuid\",\n        cuid2: \"cuid2\",\n        ulid: \"ULID\",\n        xid: \"XID\",\n        ksuid: \"KSUID\",\n        datetime: \"თარიღი-დრო\",\n        date: \"თარიღი\",\n        time: \"დრო\",\n        duration: \"ხანგრძლივობა\",\n        ipv4: \"IPv4 მისამართი\",\n        ipv6: \"IPv6 მისამართი\",\n        mac: \"MAC მისამართი\",\n        cidrv4: \"IPv4 დიაპაზონი\",\n        cidrv6: \"IPv6 დიაპაზონი\",\n        base64: \"base64-კოდირებული ველი\",\n        base64url: \"base64url-კოდირებული ველი\",\n        json_string: \"JSON ველი\",\n        e164: \"E.164 ნომერი\",\n        credit_card: \"საკრედიტო ბარათის ნომერი\",\n        currency_code: \"ვალუტის კოდი\",\n        iban: \"IBAN\",\n        jwt: \"JWT\",\n        template_literal: \"შეყვანა\",\n    };\n    const TypeDictionary = {\n        nan: \"NaN\",\n        number: \"რიცხვი\",\n        string: \"ველი\",\n        boolean: \"ბულეანი\",\n        function: \"ფუნქცია\",\n        array: \"მასივი\",\n    };\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `არასწორი შეყვანა: მოსალოდნელი instanceof ${issue.expected}, მიღებული ${received}`;\n                }\n                return `არასწორი შეყვანა: მოსალოდნელი ${expected}, მიღებული ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `არასწორი შეყვანა: მოსალოდნელი ${util.stringifyPrimitive(issue.values[0])}`;\n                return `არასწორი ვარიანტი: მოსალოდნელია ერთ-ერთი ${util.joinValues(issue.values, \"|\")}-დან`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `ზედმეტად დიდი: მოსალოდნელი ${issue.origin ?? \"მნიშვნელობა\"} ${sizing.verb} ${adj}${issue.maximum.toString()} ${sizing.unit}`;\n                return `ზედმეტად დიდი: მოსალოდნელი ${issue.origin ?? \"მნიშვნელობა\"} იყოს ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `ზედმეტად პატარა: მოსალოდნელი ${issue.origin} ${sizing.verb} ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `ზედმეტად პატარა: მოსალოდნელი ${issue.origin} იყოს ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `არასწორი ველი: უნდა იწყებოდეს \"${_issue.prefix}\"-ით`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `არასწორი ველი: უნდა მთავრდებოდეს \"${_issue.suffix}\"-ით`;\n                if (_issue.format === \"includes\")\n                    return `არასწორი ველი: უნდა შეიცავდეს \"${_issue.includes}\"-ს`;\n                if (_issue.format === \"regex\")\n                    return `არასწორი ველი: უნდა შეესაბამებოდეს შაბლონს ${_issue.pattern}`;\n                return `არასწორი ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `არასწორი რიცხვი: უნდა იყოს ${issue.divisor}-ის ჯერადი`;\n            case \"unrecognized_keys\":\n                return `უცნობი გასაღებ${issue.keys.length > 1 ? \"ები\" : \"ი\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `არასწორი გასაღები ${issue.origin}-ში`;\n            case \"invalid_union\":\n                return \"არასწორი შეყვანა\";\n            case \"invalid_element\":\n                return `არასწორი მნიშვნელობა ${issue.origin}-ში`;\n            default:\n                return `არასწორი შეყვანა`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_00fade6b01(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_00fade6b01, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_00fade6b01), (state, ))
                value_9 = _roots.keep(value_8())
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_3, value_4, value_5, value_6, value_7, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_2, value_12)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba = False
def fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                value_2 = _Cell(value_1)
                value_3 = _Vector([value_2], 1)
                local_t2p_l1_135d58562b_3 = _roots.bind(_Cell(value_3))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_5 = local_t2p_l1_135d58562b_3
                _roots.operands[0].append(value_5)
                return value_5
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fb9e511cb0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fb9e511cb0(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fb9e511cb0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb9e511cb0, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb9e511cb0:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fb9e511cb0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_79308df218(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_79308df218, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_79308df218), (state, ))
                value_6 = _roots.keep(value_5())
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleCellExp_ec621e7623(state, value_1, value_3, value_4, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _roots.keep(_Vector([value_9], 1))
                local_t2p_l2_2f5406a576_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l2_2f5406a576_10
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

def fn____npm_cache_packages_e149b34141797f1bdf_586ef47886(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_586ef47886"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            try:
                value_1 = _Vector([], 0)
                local_t2p_l3_4724bf89c3_1 = _roots.bind(_Cell(value_1))
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_3 = local_t2p_l3_4724bf89c3_1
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5ded7992ae = False
def fn____npm_cache_packages_e149b34141797f1bdf_5ded7992ae(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5ded7992ae"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ded7992ae, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ded7992ae:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5ded7992ae = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ef7155dfdd = False
def fn____npm_cache_packages_e149b34141797f1bdf_ef7155dfdd(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ef7155dfdd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef7155dfdd, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef7155dfdd:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ef7155dfdd = True
    with state._heap.frame(state, (local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l4_683efe3e44_0.get()
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = local_t2p_l9_48b1474cb7_5.get()
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_10, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l10_bfb1783f2d_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l10_bfb1783f2d_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_15 = local_t2p_l10_bfb1783f2d_13
                    value_16 = value_15.tag
                    value_17 = value_16 == 0
                    value_18 = value_17
                    if not value_17:
                        value_19 = local_t2p_l10_bfb1783f2d_13
                        value_20 = value_19.tag
                        value_21 = value_20 == 1
                        value_18 = value_21
                    if value_18:
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_23)
                        value_22 = value_23
                    else:
                        value_24 = local_t2p_l10_bfb1783f2d_13
                        value_22 = value_24
                    value_25 = _roots.keep(value_22)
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
            try:
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_26)
                return value_26
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff = False
def fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff = True
    with state._heap.frame(state, (local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l11_3de17e38ad_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l15_c11a0aeb31_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l12_ce5cecb714_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l13_7c5e0b83ce_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l14_1e0578a88a_3.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l15_c11a0aeb31_4.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(0.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_ef7155dfdd(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c680fa80bb = False
def fn____npm_cache_packages_e149b34141797f1bdf_c680fa80bb(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c680fa80bb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c680fa80bb, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563, unit_fa6d08b650da
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c680fa80bb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_js.runtime.units.runtime_source.regexp_691c9c7739.functions import part_5 as unit_fa6d08b650da
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c680fa80bb = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l22_ac72df1520_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l23_70c7383ef8_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l23_70c7383ef8_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l24_80c640f929_12 = 11
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_14 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_16 = local_t2p_l24_80c640f929_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l23_70c7383ef8_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_23()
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
                                    value_24 = local_t2p_l24_80c640f929_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l23_70c7383ef8_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_31()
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
                                    value_32 = local_t2p_l24_80c640f929_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l23_70c7383ef8_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_39()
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
                                    value_40 = local_t2p_l24_80c640f929_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l23_70c7383ef8_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_47()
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
                                    value_48 = local_t2p_l24_80c640f929_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l23_70c7383ef8_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_55()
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
                                    value_56 = local_t2p_l24_80c640f929_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l23_70c7383ef8_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_63()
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
                                    value_64 = local_t2p_l24_80c640f929_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l23_70c7383ef8_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_71()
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
                                    value_72 = local_t2p_l24_80c640f929_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l23_70c7383ef8_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_79()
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
                                    value_80 = local_t2p_l24_80c640f929_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l23_70c7383ef8_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_87()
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
                                    value_88 = local_t2p_l24_80c640f929_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l23_70c7383ef8_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_95()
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
                                    value_96 = local_t2p_l24_80c640f929_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            try:
                                                local_t2p_l24_80c640f929_12 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_98()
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
                                    value_99 = local_t2p_l24_80c640f929_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l25_e68f9c066f_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l26_3953cfda15_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l26_3953cfda15_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l27_bbe1d21ecf_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l25_e68f9c066f_104
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_116 = local_t2p_l18_8601e4b9fd_2.get()
                                                                _stmt_stack[-1].append(value_116)
                                                                value_117 = _Cell(value_116)
                                                                _stmt_stack[-1].append(value_117)
                                                                value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                                _stmt_stack[-1].append(value_118)
                                                                value_119 = _Cell(value_118)
                                                                _stmt_stack[-1].append(value_119)
                                                                value_120 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_120)
                                                                value_121 = _Cell(value_120)
                                                                _stmt_stack[-1].append(value_121)
                                                                value_122 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_121, value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell(value_123)
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_119, value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                local_t2p_l28_fa5f01525c_125 = value_125
                                                                _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_125)
                                                            value_127 = local_t2p_l28_fa5f01525c_125
                                                            value_128 = value_127.tag
                                                            value_129 = value_128 == 0
                                                            value_130 = value_129
                                                            if not value_129:
                                                                value_131 = local_t2p_l28_fa5f01525c_125
                                                                value_132 = value_131.tag
                                                                value_133 = value_132 == 1
                                                                value_130 = value_133
                                                            if value_130:
                                                                value_135 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_135)
                                                                value_136 = _Cell(value_135)
                                                                _stmt_stack[-1].append(value_136)
                                                                value_137 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_137)
                                                                value_138 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_136, value_137)
                                                                _stmt_stack[-1].append(value_138)
                                                                value_134 = value_138
                                                            else:
                                                                value_139 = local_t2p_l28_fa5f01525c_125
                                                                value_134 = value_139
                                                            value_140 = _roots.keep(value_134)
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_141)
                                                    with _roots.heap.statement_context:
                                                        value_143 = local_t2p_l26_3953cfda15_108
                                                        value_144 = _Cell(value_143)
                                                        _stmt_stack[-1].append(value_144)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_145 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_145)
                                                                value_146 = _Cell(value_145)
                                                                _stmt_stack[-1].append(value_146)
                                                                value_147 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                local_t2p_l29_4c5d1997b2_147 = value_147
                                                                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_147)
                                                            with _roots.heap.statement_context:
                                                                value_149 = local_t2p_l29_4c5d1997b2_147
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = "parsedType"
                                                                value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                                                _stmt_stack[-1].append(value_152)
                                                                value_153 = _Cell(value_152)
                                                                _stmt_stack[-1].append(value_153)
                                                                value_154 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_150, value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                local_t2p_l30_f4b3324412_154 = value_154
                                                                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_154)
                                                            with _roots.heap.statement_context:
                                                                value_156 = local_t2p_l29_4c5d1997b2_147
                                                                value_157 = _Cell(value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                value_158 = local_t2p_l30_f4b3324412_154
                                                                value_159 = _Cell(value_158)
                                                                _stmt_stack[-1].append(value_159)
                                                                value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_157, value_159)
                                                                _stmt_stack[-1].append(value_160)
                                                                local_t2p_l31_c45a39a612_160 = value_160
                                                                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_160)
                                                            value_162 = local_t2p_l31_c45a39a612_160
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = local_t2p_l29_4c5d1997b2_147
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = local_t2p_l30_f4b3324412_154
                                                            value_167 = _Cell(value_166)
                                                            _stmt_stack[-1].append(value_167)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_168 = local_t2p_l22_ac72df1520_6.get()
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = _Cell(value_168)
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = _Cell("input")
                                                                    _stmt_stack[-1].append(value_170)
                                                                    value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                                    _stmt_stack[-1].append(value_171)
                                                                    value_172 = _Cell(value_171)
                                                                    _stmt_stack[-1].append(value_172)
                                                                    value_173 = _roots.keep(_Vector([value_172], 1))
                                                                    local_t2p_l32_adacdc6612_173 = _roots.bind(_Cell(value_173))
                                                                value_175 = _roots.keep(local_t2p_l32_adacdc6612_173)
                                                                value_176 = value_175
                                                            value_177 = _Cell(value_176)
                                                            _stmt_stack[-1].append(value_177)
                                                            value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_163, value_165, value_167, value_177)
                                                            _stmt_stack[-1].append(value_178)
                                                            value_179 = value_178
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_180)
                                                    with _roots.heap.statement_context:
                                                        value_182 = local_t2p_l27_bbe1d21ecf_112
                                                        value_183 = _Cell(value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_184 = local_t2p_l18_8601e4b9fd_2.get()
                                                                _stmt_stack[-1].append(value_184)
                                                                value_185 = _Cell(value_184)
                                                                _stmt_stack[-1].append(value_185)
                                                                value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                                                                _stmt_stack[-1].append(value_186)
                                                                value_187 = _Cell(value_186)
                                                                _stmt_stack[-1].append(value_187)
                                                                value_188 = local_t2p_l26_3953cfda15_108
                                                                value_189 = _Cell(value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = _Cell(value_190)
                                                                _stmt_stack[-1].append(value_191)
                                                                value_192 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_187, value_191)
                                                                _stmt_stack[-1].append(value_192)
                                                                local_t2p_l33_2273933e52_192 = value_192
                                                                _roots.scopes[-1].append(local_t2p_l33_2273933e52_192)
                                                            value_194 = local_t2p_l33_2273933e52_192
                                                            value_195 = value_194.tag
                                                            value_196 = value_195 == 0
                                                            value_197 = value_196
                                                            if not value_196:
                                                                value_198 = local_t2p_l33_2273933e52_192
                                                                value_199 = value_198.tag
                                                                value_200 = value_199 == 1
                                                                value_197 = value_200
                                                            if value_197:
                                                                value_202 = local_t2p_l26_3953cfda15_108
                                                                value_203 = _Cell(value_202)
                                                                _stmt_stack[-1].append(value_203)
                                                                value_204 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_201 = value_204
                                                            else:
                                                                value_205 = local_t2p_l33_2273933e52_192
                                                                value_201 = value_205
                                                            value_206 = _roots.keep(value_201)
                                                        value_207 = _Cell(value_206)
                                                        _stmt_stack[-1].append(value_207)
                                                        value_208 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_183, value_207)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_209 = _Cell("/^[A-Z]/")
                                                                _stmt_stack[-1].append(value_209)
                                                                value_210 = unit_fa6d08b650da.fn_t2p_rt_regexp_ts_jsRegExpLiteral_46709___a2263e0b68(state, value_209)
                                                                _stmt_stack[-1].append(value_210)
                                                                local_t2p_l34_ff37ecc8ca_210 = value_210
                                                                _roots.scopes[-1].append(local_t2p_l34_ff37ecc8ca_210)
                                                            with _roots.heap.statement_context:
                                                                value_212 = local_t2p_l34_ff37ecc8ca_210
                                                                value_213 = _Cell(value_212)
                                                                _stmt_stack[-1].append(value_213)
                                                                value_214 = "test"
                                                                value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = _Cell(value_215)
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_213, value_216)
                                                                _stmt_stack[-1].append(value_217)
                                                                local_t2p_l35_b2aa569bbd_217 = value_217
                                                                _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_217)
                                                            with _roots.heap.statement_context:
                                                                value_219 = local_t2p_l34_ff37ecc8ca_210
                                                                value_220 = _Cell(value_219)
                                                                _stmt_stack[-1].append(value_220)
                                                                value_221 = local_t2p_l35_b2aa569bbd_217
                                                                value_222 = _Cell(value_221)
                                                                _stmt_stack[-1].append(value_222)
                                                                value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_220, value_222)
                                                                _stmt_stack[-1].append(value_223)
                                                                local_t2p_l36_817f2a98e4_223 = value_223
                                                                _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_223)
                                                            value_225 = local_t2p_l36_817f2a98e4_223
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = local_t2p_l34_ff37ecc8ca_210
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = local_t2p_l35_b2aa569bbd_217
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_231 = local_t2p_l22_ac72df1520_6.get()
                                                                    _stmt_stack[-1].append(value_231)
                                                                    value_232 = _Cell(value_231)
                                                                    _stmt_stack[-1].append(value_232)
                                                                    value_233 = _Cell("expected")
                                                                    _stmt_stack[-1].append(value_233)
                                                                    value_234 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_232, value_233)
                                                                    _stmt_stack[-1].append(value_234)
                                                                    value_235 = _Cell(value_234)
                                                                    _stmt_stack[-1].append(value_235)
                                                                    value_236 = _roots.keep(_Vector([value_235], 1))
                                                                    local_t2p_l37_91a9f6584d_236 = _roots.bind(_Cell(value_236))
                                                                value_238 = _roots.keep(local_t2p_l37_91a9f6584d_236)
                                                                value_239 = value_238
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_226, value_228, value_230, value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = value_241
                                                        value_243 = _Cell(value_242)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_243)
                                                        if value_244:
                                                            with _roots.heap.statement_context:
                                                                value_245 = "არასწორი შეყვანა: მოსალოდნელი instanceof "
                                                                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_245,))
                                                                _stmt_stack[-1].append(value_246)
                                                                value_247 = _Cell(value_246)
                                                                _stmt_stack[-1].append(value_247)
                                                                value_248 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_248)
                                                                value_249 = _Cell(value_248)
                                                                _stmt_stack[-1].append(value_249)
                                                                value_250 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_249, value_250)
                                                                _stmt_stack[-1].append(value_251)
                                                                value_252 = _Cell(value_251)
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = _Cell(value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_247, value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = _Cell(value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                value_257 = ", მიღებული "
                                                                value_258 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_257,))
                                                                _stmt_stack[-1].append(value_258)
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = local_t2p_l27_bbe1d21ecf_112
                                                                value_261 = _Cell(value_260)
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = _Cell(value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                value_264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_263)
                                                                _stmt_stack[-1].append(value_264)
                                                                value_265 = _Cell(value_264)
                                                                _stmt_stack[-1].append(value_265)
                                                                value_266 = ""
                                                                value_267 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_266,))
                                                                _stmt_stack[-1].append(value_267)
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_265, value_268)
                                                                _stmt_stack[-1].append(value_269)
                                                                value_270 = _Cell(value_269)
                                                                _stmt_stack[-1].append(value_270)
                                                                value_271 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_259, value_270)
                                                                _stmt_stack[-1].append(value_271)
                                                                value_272 = _Cell(value_271)
                                                                _stmt_stack[-1].append(value_272)
                                                                value_273 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_256, value_272)
                                                                _stmt_stack[-1].append(value_273)
                                                                raise _Return(value_273)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_274 = "არასწორი შეყვანა: მოსალოდნელი "
                                                        value_275 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_274,))
                                                        _stmt_stack[-1].append(value_275)
                                                        value_276 = _Cell(value_275)
                                                        _stmt_stack[-1].append(value_276)
                                                        value_277 = local_t2p_l25_e68f9c066f_104
                                                        value_278 = _Cell(value_277)
                                                        _stmt_stack[-1].append(value_278)
                                                        value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                                                        _stmt_stack[-1].append(value_279)
                                                        value_280 = _Cell(value_279)
                                                        _stmt_stack[-1].append(value_280)
                                                        value_281 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_280)
                                                        _stmt_stack[-1].append(value_281)
                                                        value_282 = _Cell(value_281)
                                                        _stmt_stack[-1].append(value_282)
                                                        value_283 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_276, value_282)
                                                        _stmt_stack[-1].append(value_283)
                                                        value_284 = _Cell(value_283)
                                                        _stmt_stack[-1].append(value_284)
                                                        value_285 = ", მიღებული "
                                                        value_286 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_285,))
                                                        _stmt_stack[-1].append(value_286)
                                                        value_287 = _Cell(value_286)
                                                        _stmt_stack[-1].append(value_287)
                                                        value_288 = local_t2p_l27_bbe1d21ecf_112
                                                        value_289 = _Cell(value_288)
                                                        _stmt_stack[-1].append(value_289)
                                                        value_290 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_289)
                                                        _stmt_stack[-1].append(value_290)
                                                        value_291 = _Cell(value_290)
                                                        _stmt_stack[-1].append(value_291)
                                                        value_292 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = _Cell(value_292)
                                                        _stmt_stack[-1].append(value_293)
                                                        value_294 = ""
                                                        value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_294,))
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_293, value_296)
                                                        _stmt_stack[-1].append(value_297)
                                                        value_298 = _Cell(value_297)
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_287, value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = _Cell(value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_284, value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        raise _Return(value_301)
                                        value_101()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_302 = local_t2p_l24_80c640f929_12
                                    value_303 = value_302 <= 1
                                    if value_303:
                                        def value_304():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                value_305 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_305)
                                                value_306 = _Cell(value_305)
                                                _stmt_stack[-1].append(value_306)
                                                value_307 = _Cell("values")
                                                _stmt_stack[-1].append(value_307)
                                                value_308 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_306, value_307)
                                                _stmt_stack[-1].append(value_308)
                                                value_309 = _Cell(value_308)
                                                _stmt_stack[-1].append(value_309)
                                                value_310 = _Cell("length")
                                                _stmt_stack[-1].append(value_310)
                                                value_311 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_309, value_310)
                                                _stmt_stack[-1].append(value_311)
                                                value_312 = _Cell(value_311)
                                                _stmt_stack[-1].append(value_312)
                                                value_313 = 1.0
                                                value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_313,))
                                                _stmt_stack[-1].append(value_314)
                                                value_315 = _Cell(value_314)
                                                _stmt_stack[-1].append(value_315)
                                                value_316 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_312, value_315)
                                                value_317 = value_316
                                                value_318 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_317,))
                                                _stmt_stack[-1].append(value_318)
                                                value_319 = _Cell(value_318)
                                                _stmt_stack[-1].append(value_319)
                                                value_320 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_319)
                                                if value_320:
                                                    with _roots.heap.statement_context:
                                                        value_321 = "არასწორი შეყვანა: მოსალოდნელი "
                                                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                                        _stmt_stack[-1].append(value_322)
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_324 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_324)
                                                                value_325 = _Cell(value_324)
                                                                _stmt_stack[-1].append(value_325)
                                                                value_326 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_325)
                                                                _stmt_stack[-1].append(value_326)
                                                                local_t2p_l38_1ba6fabe56_326 = value_326
                                                                _roots.scopes[-1].append(local_t2p_l38_1ba6fabe56_326)
                                                            with _roots.heap.statement_context:
                                                                value_328 = local_t2p_l38_1ba6fabe56_326
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = "stringifyPrimitive"
                                                                value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = _Cell(value_331)
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_329, value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                local_t2p_l39_f5e4bdac94_333 = value_333
                                                                _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_333)
                                                            with _roots.heap.statement_context:
                                                                value_335 = local_t2p_l38_1ba6fabe56_326
                                                                value_336 = _Cell(value_335)
                                                                _stmt_stack[-1].append(value_336)
                                                                value_337 = local_t2p_l39_f5e4bdac94_333
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_336, value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                local_t2p_l40_8779ef86a9_339 = value_339
                                                                _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_339)
                                                            value_341 = local_t2p_l40_8779ef86a9_339
                                                            value_342 = _Cell(value_341)
                                                            _stmt_stack[-1].append(value_342)
                                                            value_343 = local_t2p_l38_1ba6fabe56_326
                                                            value_344 = _Cell(value_343)
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = local_t2p_l39_f5e4bdac94_333
                                                            value_346 = _Cell(value_345)
                                                            _stmt_stack[-1].append(value_346)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_347 = local_t2p_l22_ac72df1520_6.get()
                                                                    _stmt_stack[-1].append(value_347)
                                                                    value_348 = _Cell(value_347)
                                                                    _stmt_stack[-1].append(value_348)
                                                                    value_349 = _Cell("values")
                                                                    _stmt_stack[-1].append(value_349)
                                                                    value_350 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_348, value_349)
                                                                    _stmt_stack[-1].append(value_350)
                                                                    value_351 = _Cell(value_350)
                                                                    _stmt_stack[-1].append(value_351)
                                                                    value_352 = 0.0
                                                                    value_353 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_352,))
                                                                    _stmt_stack[-1].append(value_353)
                                                                    value_354 = _Cell(value_353)
                                                                    _stmt_stack[-1].append(value_354)
                                                                    value_355 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_351, value_354)
                                                                    _stmt_stack[-1].append(value_355)
                                                                    value_356 = _Cell(value_355)
                                                                    _stmt_stack[-1].append(value_356)
                                                                    value_357 = _roots.keep(_Vector([value_356], 1))
                                                                    local_t2p_l41_2e65edf862_357 = _roots.bind(_Cell(value_357))
                                                                value_359 = _roots.keep(local_t2p_l41_2e65edf862_357)
                                                                value_360 = value_359
                                                            value_361 = _Cell(value_360)
                                                            _stmt_stack[-1].append(value_361)
                                                            value_362 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_342, value_344, value_346, value_361)
                                                            _stmt_stack[-1].append(value_362)
                                                            value_363 = value_362
                                                        value_364 = _Cell(value_363)
                                                        _stmt_stack[-1].append(value_364)
                                                        value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = _Cell(value_365)
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = ""
                                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = _Cell(value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_366, value_369)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = _Cell(value_370)
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_323, value_371)
                                                        _stmt_stack[-1].append(value_372)
                                                        raise _Return(value_372)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_373 = "არასწორი ვარიანტი: მოსალოდნელია ერთ-ერთი "
                                                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                _stmt_stack[-1].append(value_374)
                                                value_375 = _Cell(value_374)
                                                _stmt_stack[-1].append(value_375)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_376 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_376)
                                                        value_377 = _Cell(value_376)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_377)
                                                        _stmt_stack[-1].append(value_378)
                                                        local_t2p_l42_cf6373f4d7_378 = value_378
                                                        _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_378)
                                                    with _roots.heap.statement_context:
                                                        value_380 = local_t2p_l42_cf6373f4d7_378
                                                        value_381 = _Cell(value_380)
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = "joinValues"
                                                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_381, value_384)
                                                        _stmt_stack[-1].append(value_385)
                                                        local_t2p_l43_afdf41e8b9_385 = value_385
                                                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_385)
                                                    with _roots.heap.statement_context:
                                                        value_387 = local_t2p_l42_cf6373f4d7_378
                                                        value_388 = _Cell(value_387)
                                                        _stmt_stack[-1].append(value_388)
                                                        value_389 = local_t2p_l43_afdf41e8b9_385
                                                        value_390 = _Cell(value_389)
                                                        _stmt_stack[-1].append(value_390)
                                                        value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_388, value_390)
                                                        _stmt_stack[-1].append(value_391)
                                                        local_t2p_l44_98e87f3811_391 = value_391
                                                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_391)
                                                    value_393 = local_t2p_l44_98e87f3811_391
                                                    value_394 = _Cell(value_393)
                                                    _stmt_stack[-1].append(value_394)
                                                    value_395 = local_t2p_l42_cf6373f4d7_378
                                                    value_396 = _Cell(value_395)
                                                    _stmt_stack[-1].append(value_396)
                                                    value_397 = local_t2p_l43_afdf41e8b9_385
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_399 = local_t2p_l22_ac72df1520_6.get()
                                                            _stmt_stack[-1].append(value_399)
                                                            value_400 = _Cell(value_399)
                                                            _stmt_stack[-1].append(value_400)
                                                            value_401 = _Cell("values")
                                                            _stmt_stack[-1].append(value_401)
                                                            value_402 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_400, value_401)
                                                            _stmt_stack[-1].append(value_402)
                                                            value_403 = _Cell(value_402)
                                                            _stmt_stack[-1].append(value_403)
                                                            value_404 = "|"
                                                            value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                                                            _stmt_stack[-1].append(value_405)
                                                            value_406 = _Cell(value_405)
                                                            _stmt_stack[-1].append(value_406)
                                                            value_407 = _roots.keep(_Vector([value_403, value_406], 2))
                                                            local_t2p_l45_43479e4ff3_407 = _roots.bind(_Cell(value_407))
                                                        value_409 = _roots.keep(local_t2p_l45_43479e4ff3_407)
                                                        value_410 = value_409
                                                    value_411 = _Cell(value_410)
                                                    _stmt_stack[-1].append(value_411)
                                                    value_412 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_394, value_396, value_398, value_411)
                                                    _stmt_stack[-1].append(value_412)
                                                    value_413 = value_412
                                                value_414 = _Cell(value_413)
                                                _stmt_stack[-1].append(value_414)
                                                value_415 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_414)
                                                _stmt_stack[-1].append(value_415)
                                                value_416 = _Cell(value_415)
                                                _stmt_stack[-1].append(value_416)
                                                value_417 = "-დან"
                                                value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                                _stmt_stack[-1].append(value_418)
                                                value_419 = _Cell(value_418)
                                                _stmt_stack[-1].append(value_419)
                                                value_420 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_416, value_419)
                                                _stmt_stack[-1].append(value_420)
                                                value_421 = _Cell(value_420)
                                                _stmt_stack[-1].append(value_421)
                                                value_422 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_375, value_421)
                                                _stmt_stack[-1].append(value_422)
                                                raise _Return(value_422)
                                        value_304()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_423 = local_t2p_l24_80c640f929_12
                                    value_424 = value_423 <= 2
                                    if value_424:
                                        def value_425():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_426 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_426)
                                                        value_427 = _Cell(False)
                                                        _stmt_stack[-1].append(value_427)
                                                        value_428 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_426, value_427)
                                                        _stmt_stack[-1].append(value_428)
                                                        local_t2p_l46_1d7e83e9bb_428 = value_428
                                                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_428)
                                                    with _roots.heap.statement_context:
                                                        value_430 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_430)
                                                        value_431 = _Cell(False)
                                                        _stmt_stack[-1].append(value_431)
                                                        value_432 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_430, value_431)
                                                        _stmt_stack[-1].append(value_432)
                                                        local_t2p_l47_e24738c294_432 = value_432
                                                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_432)
                                                    with _roots.heap.statement_context:
                                                        value_434 = local_t2p_l46_1d7e83e9bb_428
                                                        value_435 = _Cell(value_434)
                                                        _stmt_stack[-1].append(value_435)
                                                        value_436 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_436)
                                                        value_437 = _Cell(value_436)
                                                        _stmt_stack[-1].append(value_437)
                                                        value_438 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_438)
                                                        value_439 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_437, value_438)
                                                        _stmt_stack[-1].append(value_439)
                                                        value_440 = _Cell(value_439)
                                                        _stmt_stack[-1].append(value_440)
                                                        value_441 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_440)
                                                        if value_441:
                                                            value_443 = "<="
                                                            value_444 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_443,))
                                                            _stmt_stack[-1].append(value_444)
                                                            value_442 = value_444
                                                        else:
                                                            value_445 = "<"
                                                            value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                                                            _stmt_stack[-1].append(value_446)
                                                            value_442 = value_446
                                                        value_447 = _Cell(value_442)
                                                        _stmt_stack[-1].append(value_447)
                                                        value_448 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_435, value_447)
                                                    with _roots.heap.statement_context:
                                                        value_449 = local_t2p_l47_e24738c294_432
                                                        value_450 = _Cell(value_449)
                                                        _stmt_stack[-1].append(value_450)
                                                        value_451 = local_t2p_l16_0ee134e0ea_0.get()
                                                        _stmt_stack[-1].append(value_451)
                                                        value_452 = _Cell(value_451)
                                                        _stmt_stack[-1].append(value_452)
                                                        value_453 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_452)
                                                        _stmt_stack[-1].append(value_453)
                                                        value_454 = _Cell(value_453)
                                                        _stmt_stack[-1].append(value_454)
                                                        value_455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_455)
                                                        value_456 = _Cell(value_455)
                                                        _stmt_stack[-1].append(value_456)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_457 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_457)
                                                                value_458 = _Cell(value_457)
                                                                _stmt_stack[-1].append(value_458)
                                                                value_459 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_459)
                                                                value_460 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_458, value_459)
                                                                _stmt_stack[-1].append(value_460)
                                                                value_461 = _Cell(value_460)
                                                                _stmt_stack[-1].append(value_461)
                                                                value_462 = _roots.keep(_Vector([value_461], 1))
                                                                local_t2p_l48_6e13c3f6c3_462 = _roots.bind(_Cell(value_462))
                                                            value_464 = _roots.keep(local_t2p_l48_6e13c3f6c3_462)
                                                            value_465 = value_464
                                                        value_466 = _Cell(value_465)
                                                        _stmt_stack[-1].append(value_466)
                                                        value_467 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_467)
                                                        value_468 = _Cell(True)
                                                        _stmt_stack[-1].append(value_468)
                                                        value_469 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_454, value_456, value_466, value_467, value_468)
                                                        _stmt_stack[-1].append(value_469)
                                                        value_470 = _Cell(value_469)
                                                        _stmt_stack[-1].append(value_470)
                                                        value_471 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_450, value_470)
                                                    with _roots.heap.statement_context:
                                                        value_472 = local_t2p_l47_e24738c294_432
                                                        value_473 = _Cell(value_472)
                                                        _stmt_stack[-1].append(value_473)
                                                        value_474 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_473)
                                                        _stmt_stack[-1].append(value_474)
                                                        value_475 = _Cell(value_474)
                                                        _stmt_stack[-1].append(value_475)
                                                        value_476 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_475)
                                                        if value_476:
                                                            with _roots.heap.statement_context:
                                                                value_477 = "ზედმეტად დიდი: მოსალოდნელი "
                                                                value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_477,))
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = _Cell(value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_480 = local_t2p_l22_ac72df1520_6.get()
                                                                        _stmt_stack[-1].append(value_480)
                                                                        value_481 = _Cell(value_480)
                                                                        _stmt_stack[-1].append(value_481)
                                                                        value_482 = _Cell("origin")
                                                                        _stmt_stack[-1].append(value_482)
                                                                        value_483 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_481, value_482)
                                                                        _stmt_stack[-1].append(value_483)
                                                                        local_t2p_l49_dfa465f779_483 = value_483
                                                                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_483)
                                                                    value_485 = local_t2p_l49_dfa465f779_483
                                                                    value_486 = value_485.tag
                                                                    value_487 = value_486 == 0
                                                                    value_488 = value_487
                                                                    if not value_487:
                                                                        value_489 = local_t2p_l49_dfa465f779_483
                                                                        value_490 = value_489.tag
                                                                        value_491 = value_490 == 1
                                                                        value_488 = value_491
                                                                    if value_488:
                                                                        value_493 = "მნიშვნელობა"
                                                                        value_494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_493,))
                                                                        _stmt_stack[-1].append(value_494)
                                                                        value_492 = value_494
                                                                    else:
                                                                        value_495 = local_t2p_l49_dfa465f779_483
                                                                        value_492 = value_495
                                                                    value_496 = _roots.keep(value_492)
                                                                value_497 = _Cell(value_496)
                                                                _stmt_stack[-1].append(value_497)
                                                                value_498 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_497)
                                                                _stmt_stack[-1].append(value_498)
                                                                value_499 = _Cell(value_498)
                                                                _stmt_stack[-1].append(value_499)
                                                                value_500 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_479, value_499)
                                                                _stmt_stack[-1].append(value_500)
                                                                value_501 = _Cell(value_500)
                                                                _stmt_stack[-1].append(value_501)
                                                                value_502 = " "
                                                                value_503 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_502,))
                                                                _stmt_stack[-1].append(value_503)
                                                                value_504 = _Cell(value_503)
                                                                _stmt_stack[-1].append(value_504)
                                                                value_505 = local_t2p_l47_e24738c294_432
                                                                value_506 = _Cell(value_505)
                                                                _stmt_stack[-1].append(value_506)
                                                                value_507 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_506)
                                                                _stmt_stack[-1].append(value_507)
                                                                value_508 = _Cell(value_507)
                                                                _stmt_stack[-1].append(value_508)
                                                                value_509 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_509)
                                                                value_510 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_508, value_509)
                                                                _stmt_stack[-1].append(value_510)
                                                                value_511 = _Cell(value_510)
                                                                _stmt_stack[-1].append(value_511)
                                                                value_512 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_511)
                                                                _stmt_stack[-1].append(value_512)
                                                                value_513 = _Cell(value_512)
                                                                _stmt_stack[-1].append(value_513)
                                                                value_514 = " "
                                                                value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                                                                _stmt_stack[-1].append(value_515)
                                                                value_516 = _Cell(value_515)
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_513, value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = _Cell(value_517)
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_504, value_518)
                                                                _stmt_stack[-1].append(value_519)
                                                                value_520 = _Cell(value_519)
                                                                _stmt_stack[-1].append(value_520)
                                                                value_521 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_501, value_520)
                                                                _stmt_stack[-1].append(value_521)
                                                                value_522 = _Cell(value_521)
                                                                _stmt_stack[-1].append(value_522)
                                                                value_523 = local_t2p_l46_1d7e83e9bb_428
                                                                value_524 = _Cell(value_523)
                                                                _stmt_stack[-1].append(value_524)
                                                                value_525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_524)
                                                                _stmt_stack[-1].append(value_525)
                                                                value_526 = _Cell(value_525)
                                                                _stmt_stack[-1].append(value_526)
                                                                value_527 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_526)
                                                                _stmt_stack[-1].append(value_527)
                                                                value_528 = _Cell(value_527)
                                                                _stmt_stack[-1].append(value_528)
                                                                value_529 = ""
                                                                value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_529,))
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = _Cell(value_530)
                                                                _stmt_stack[-1].append(value_531)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_532 = local_t2p_l22_ac72df1520_6.get()
                                                                        _stmt_stack[-1].append(value_532)
                                                                        value_533 = _Cell(value_532)
                                                                        _stmt_stack[-1].append(value_533)
                                                                        value_534 = _Cell("maximum")
                                                                        _stmt_stack[-1].append(value_534)
                                                                        value_535 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_533, value_534)
                                                                        _stmt_stack[-1].append(value_535)
                                                                        local_t2p_l50_a93244f920_535 = value_535
                                                                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_535)
                                                                    with _roots.heap.statement_context:
                                                                        value_537 = local_t2p_l50_a93244f920_535
                                                                        value_538 = _Cell(value_537)
                                                                        _stmt_stack[-1].append(value_538)
                                                                        value_539 = "toString"
                                                                        value_540 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_539,))
                                                                        _stmt_stack[-1].append(value_540)
                                                                        value_541 = _Cell(value_540)
                                                                        _stmt_stack[-1].append(value_541)
                                                                        value_542 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_538, value_541)
                                                                        _stmt_stack[-1].append(value_542)
                                                                        local_t2p_l51_495981ac44_542 = value_542
                                                                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_542)
                                                                    with _roots.heap.statement_context:
                                                                        value_544 = local_t2p_l50_a93244f920_535
                                                                        value_545 = _Cell(value_544)
                                                                        _stmt_stack[-1].append(value_545)
                                                                        value_546 = local_t2p_l51_495981ac44_542
                                                                        value_547 = _Cell(value_546)
                                                                        _stmt_stack[-1].append(value_547)
                                                                        value_548 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_545, value_547)
                                                                        _stmt_stack[-1].append(value_548)
                                                                        local_t2p_l52_4223434bf1_548 = value_548
                                                                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_548)
                                                                    value_550 = local_t2p_l52_4223434bf1_548
                                                                    value_551 = _Cell(value_550)
                                                                    _stmt_stack[-1].append(value_551)
                                                                    value_552 = local_t2p_l50_a93244f920_535
                                                                    value_553 = _Cell(value_552)
                                                                    _stmt_stack[-1].append(value_553)
                                                                    value_554 = local_t2p_l51_495981ac44_542
                                                                    value_555 = _Cell(value_554)
                                                                    _stmt_stack[-1].append(value_555)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_556 = _Vector([], 0)
                                                                            local_t2p_l53_5fc9cb59f5_556 = _roots.bind(_Cell(value_556))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_558 = _roots.keep(local_t2p_l53_5fc9cb59f5_556)
                                                                        value_559 = value_558
                                                                    value_560 = _Cell(value_559)
                                                                    _stmt_stack[-1].append(value_560)
                                                                    value_561 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_551, value_553, value_555, value_560)
                                                                    _stmt_stack[-1].append(value_561)
                                                                    value_562 = value_561
                                                                value_563 = _Cell(value_562)
                                                                _stmt_stack[-1].append(value_563)
                                                                value_564 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_563)
                                                                _stmt_stack[-1].append(value_564)
                                                                value_565 = _Cell(value_564)
                                                                _stmt_stack[-1].append(value_565)
                                                                value_566 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_531, value_565)
                                                                _stmt_stack[-1].append(value_566)
                                                                value_567 = _Cell(value_566)
                                                                _stmt_stack[-1].append(value_567)
                                                                value_568 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_528, value_567)
                                                                _stmt_stack[-1].append(value_568)
                                                                value_569 = _Cell(value_568)
                                                                _stmt_stack[-1].append(value_569)
                                                                value_570 = " "
                                                                value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_570,))
                                                                _stmt_stack[-1].append(value_571)
                                                                value_572 = _Cell(value_571)
                                                                _stmt_stack[-1].append(value_572)
                                                                value_573 = local_t2p_l47_e24738c294_432
                                                                value_574 = _Cell(value_573)
                                                                _stmt_stack[-1].append(value_574)
                                                                value_575 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_574)
                                                                _stmt_stack[-1].append(value_575)
                                                                value_576 = _Cell(value_575)
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_577)
                                                                value_578 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_576, value_577)
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = _Cell(value_578)
                                                                _stmt_stack[-1].append(value_579)
                                                                value_580 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_579)
                                                                _stmt_stack[-1].append(value_580)
                                                                value_581 = _Cell(value_580)
                                                                _stmt_stack[-1].append(value_581)
                                                                value_582 = ""
                                                                value_583 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_582,))
                                                                _stmt_stack[-1].append(value_583)
                                                                value_584 = _Cell(value_583)
                                                                _stmt_stack[-1].append(value_584)
                                                                value_585 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_581, value_584)
                                                                _stmt_stack[-1].append(value_585)
                                                                value_586 = _Cell(value_585)
                                                                _stmt_stack[-1].append(value_586)
                                                                value_587 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_572, value_586)
                                                                _stmt_stack[-1].append(value_587)
                                                                value_588 = _Cell(value_587)
                                                                _stmt_stack[-1].append(value_588)
                                                                value_589 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_569, value_588)
                                                                _stmt_stack[-1].append(value_589)
                                                                value_590 = _Cell(value_589)
                                                                _stmt_stack[-1].append(value_590)
                                                                value_591 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_522, value_590)
                                                                _stmt_stack[-1].append(value_591)
                                                                raise _Return(value_591)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_592 = "ზედმეტად დიდი: მოსალოდნელი "
                                                        value_593 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_592,))
                                                        _stmt_stack[-1].append(value_593)
                                                        value_594 = _Cell(value_593)
                                                        _stmt_stack[-1].append(value_594)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_595 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_595)
                                                                value_596 = _Cell(value_595)
                                                                _stmt_stack[-1].append(value_596)
                                                                value_597 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_597)
                                                                value_598 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_596, value_597)
                                                                _stmt_stack[-1].append(value_598)
                                                                local_t2p_l54_0591951947_598 = value_598
                                                                _roots.scopes[-1].append(local_t2p_l54_0591951947_598)
                                                            value_600 = local_t2p_l54_0591951947_598
                                                            value_601 = value_600.tag
                                                            value_602 = value_601 == 0
                                                            value_603 = value_602
                                                            if not value_602:
                                                                value_604 = local_t2p_l54_0591951947_598
                                                                value_605 = value_604.tag
                                                                value_606 = value_605 == 1
                                                                value_603 = value_606
                                                            if value_603:
                                                                value_608 = "მნიშვნელობა"
                                                                value_609 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_608,))
                                                                _stmt_stack[-1].append(value_609)
                                                                value_607 = value_609
                                                            else:
                                                                value_610 = local_t2p_l54_0591951947_598
                                                                value_607 = value_610
                                                            value_611 = _roots.keep(value_607)
                                                        value_612 = _Cell(value_611)
                                                        _stmt_stack[-1].append(value_612)
                                                        value_613 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_612)
                                                        _stmt_stack[-1].append(value_613)
                                                        value_614 = _Cell(value_613)
                                                        _stmt_stack[-1].append(value_614)
                                                        value_615 = " იყოს "
                                                        value_616 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_615,))
                                                        _stmt_stack[-1].append(value_616)
                                                        value_617 = _Cell(value_616)
                                                        _stmt_stack[-1].append(value_617)
                                                        value_618 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_614, value_617)
                                                        _stmt_stack[-1].append(value_618)
                                                        value_619 = _Cell(value_618)
                                                        _stmt_stack[-1].append(value_619)
                                                        value_620 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_594, value_619)
                                                        _stmt_stack[-1].append(value_620)
                                                        value_621 = _Cell(value_620)
                                                        _stmt_stack[-1].append(value_621)
                                                        value_622 = local_t2p_l46_1d7e83e9bb_428
                                                        value_623 = _Cell(value_622)
                                                        _stmt_stack[-1].append(value_623)
                                                        value_624 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_623)
                                                        _stmt_stack[-1].append(value_624)
                                                        value_625 = _Cell(value_624)
                                                        _stmt_stack[-1].append(value_625)
                                                        value_626 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_625)
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = _Cell(value_626)
                                                        _stmt_stack[-1].append(value_627)
                                                        value_628 = ""
                                                        value_629 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_628,))
                                                        _stmt_stack[-1].append(value_629)
                                                        value_630 = _Cell(value_629)
                                                        _stmt_stack[-1].append(value_630)
                                                        value_631 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_627, value_630)
                                                        _stmt_stack[-1].append(value_631)
                                                        value_632 = _Cell(value_631)
                                                        _stmt_stack[-1].append(value_632)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_633 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_633)
                                                                value_634 = _Cell(value_633)
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_634, value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                local_t2p_l55_88de113ff7_636 = value_636
                                                                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_636)
                                                            with _roots.heap.statement_context:
                                                                value_638 = local_t2p_l55_88de113ff7_636
                                                                value_639 = _Cell(value_638)
                                                                _stmt_stack[-1].append(value_639)
                                                                value_640 = "toString"
                                                                value_641 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_640,))
                                                                _stmt_stack[-1].append(value_641)
                                                                value_642 = _Cell(value_641)
                                                                _stmt_stack[-1].append(value_642)
                                                                value_643 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_639, value_642)
                                                                _stmt_stack[-1].append(value_643)
                                                                local_t2p_l56_3eec12e389_643 = value_643
                                                                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_643)
                                                            with _roots.heap.statement_context:
                                                                value_645 = local_t2p_l55_88de113ff7_636
                                                                value_646 = _Cell(value_645)
                                                                _stmt_stack[-1].append(value_646)
                                                                value_647 = local_t2p_l56_3eec12e389_643
                                                                value_648 = _Cell(value_647)
                                                                _stmt_stack[-1].append(value_648)
                                                                value_649 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_646, value_648)
                                                                _stmt_stack[-1].append(value_649)
                                                                local_t2p_l57_b6d032597d_649 = value_649
                                                                _roots.scopes[-1].append(local_t2p_l57_b6d032597d_649)
                                                            value_651 = local_t2p_l57_b6d032597d_649
                                                            value_652 = _Cell(value_651)
                                                            _stmt_stack[-1].append(value_652)
                                                            value_653 = local_t2p_l55_88de113ff7_636
                                                            value_654 = _Cell(value_653)
                                                            _stmt_stack[-1].append(value_654)
                                                            value_655 = local_t2p_l56_3eec12e389_643
                                                            value_656 = _Cell(value_655)
                                                            _stmt_stack[-1].append(value_656)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_657 = _Vector([], 0)
                                                                    local_t2p_l58_6c79e4146d_657 = _roots.bind(_Cell(value_657))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_659 = _roots.keep(local_t2p_l58_6c79e4146d_657)
                                                                value_660 = value_659
                                                            value_661 = _Cell(value_660)
                                                            _stmt_stack[-1].append(value_661)
                                                            value_662 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_652, value_654, value_656, value_661)
                                                            _stmt_stack[-1].append(value_662)
                                                            value_663 = value_662
                                                        value_664 = _Cell(value_663)
                                                        _stmt_stack[-1].append(value_664)
                                                        value_665 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_664)
                                                        _stmt_stack[-1].append(value_665)
                                                        value_666 = _Cell(value_665)
                                                        _stmt_stack[-1].append(value_666)
                                                        value_667 = ""
                                                        value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_667,))
                                                        _stmt_stack[-1].append(value_668)
                                                        value_669 = _Cell(value_668)
                                                        _stmt_stack[-1].append(value_669)
                                                        value_670 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_666, value_669)
                                                        _stmt_stack[-1].append(value_670)
                                                        value_671 = _Cell(value_670)
                                                        _stmt_stack[-1].append(value_671)
                                                        value_672 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_632, value_671)
                                                        _stmt_stack[-1].append(value_672)
                                                        value_673 = _Cell(value_672)
                                                        _stmt_stack[-1].append(value_673)
                                                        value_674 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_621, value_673)
                                                        _stmt_stack[-1].append(value_674)
                                                        raise _Return(value_674)
                                        value_425()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_675 = local_t2p_l24_80c640f929_12
                                    value_676 = value_675 <= 3
                                    if value_676:
                                        def value_677():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_678 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_678)
                                                        value_679 = _Cell(False)
                                                        _stmt_stack[-1].append(value_679)
                                                        value_680 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_678, value_679)
                                                        _stmt_stack[-1].append(value_680)
                                                        local_t2p_l59_1390630493_680 = value_680
                                                        _roots.scopes[-1].append(local_t2p_l59_1390630493_680)
                                                    with _roots.heap.statement_context:
                                                        value_682 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_682)
                                                        value_683 = _Cell(False)
                                                        _stmt_stack[-1].append(value_683)
                                                        value_684 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_682, value_683)
                                                        _stmt_stack[-1].append(value_684)
                                                        local_t2p_l60_9f8a8b22eb_684 = value_684
                                                        _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_684)
                                                    with _roots.heap.statement_context:
                                                        value_686 = local_t2p_l59_1390630493_680
                                                        value_687 = _Cell(value_686)
                                                        _stmt_stack[-1].append(value_687)
                                                        value_688 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_688)
                                                        value_689 = _Cell(value_688)
                                                        _stmt_stack[-1].append(value_689)
                                                        value_690 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_690)
                                                        value_691 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_689, value_690)
                                                        _stmt_stack[-1].append(value_691)
                                                        value_692 = _Cell(value_691)
                                                        _stmt_stack[-1].append(value_692)
                                                        value_693 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_692)
                                                        if value_693:
                                                            value_695 = ">="
                                                            value_696 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_695,))
                                                            _stmt_stack[-1].append(value_696)
                                                            value_694 = value_696
                                                        else:
                                                            value_697 = ">"
                                                            value_698 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_697,))
                                                            _stmt_stack[-1].append(value_698)
                                                            value_694 = value_698
                                                        value_699 = _Cell(value_694)
                                                        _stmt_stack[-1].append(value_699)
                                                        value_700 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_687, value_699)
                                                    with _roots.heap.statement_context:
                                                        value_701 = local_t2p_l60_9f8a8b22eb_684
                                                        value_702 = _Cell(value_701)
                                                        _stmt_stack[-1].append(value_702)
                                                        value_703 = local_t2p_l16_0ee134e0ea_0.get()
                                                        _stmt_stack[-1].append(value_703)
                                                        value_704 = _Cell(value_703)
                                                        _stmt_stack[-1].append(value_704)
                                                        value_705 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_704)
                                                        _stmt_stack[-1].append(value_705)
                                                        value_706 = _Cell(value_705)
                                                        _stmt_stack[-1].append(value_706)
                                                        value_707 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_707)
                                                        value_708 = _Cell(value_707)
                                                        _stmt_stack[-1].append(value_708)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_709 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_709)
                                                                value_710 = _Cell(value_709)
                                                                _stmt_stack[-1].append(value_710)
                                                                value_711 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_711)
                                                                value_712 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_710, value_711)
                                                                _stmt_stack[-1].append(value_712)
                                                                value_713 = _Cell(value_712)
                                                                _stmt_stack[-1].append(value_713)
                                                                value_714 = _roots.keep(_Vector([value_713], 1))
                                                                local_t2p_l61_2f58a2b6a6_714 = _roots.bind(_Cell(value_714))
                                                            value_716 = _roots.keep(local_t2p_l61_2f58a2b6a6_714)
                                                            value_717 = value_716
                                                        value_718 = _Cell(value_717)
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = _Cell(True)
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_706, value_708, value_718, value_719, value_720)
                                                        _stmt_stack[-1].append(value_721)
                                                        value_722 = _Cell(value_721)
                                                        _stmt_stack[-1].append(value_722)
                                                        value_723 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_702, value_722)
                                                    with _roots.heap.statement_context:
                                                        value_724 = local_t2p_l60_9f8a8b22eb_684
                                                        value_725 = _Cell(value_724)
                                                        _stmt_stack[-1].append(value_725)
                                                        value_726 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_725)
                                                        _stmt_stack[-1].append(value_726)
                                                        value_727 = _Cell(value_726)
                                                        _stmt_stack[-1].append(value_727)
                                                        value_728 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_727)
                                                        if value_728:
                                                            with _roots.heap.statement_context:
                                                                value_729 = "ზედმეტად პატარა: მოსალოდნელი "
                                                                value_730 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_729,))
                                                                _stmt_stack[-1].append(value_730)
                                                                value_731 = _Cell(value_730)
                                                                _stmt_stack[-1].append(value_731)
                                                                value_732 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_732)
                                                                value_733 = _Cell(value_732)
                                                                _stmt_stack[-1].append(value_733)
                                                                value_734 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_734)
                                                                value_735 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_733, value_734)
                                                                _stmt_stack[-1].append(value_735)
                                                                value_736 = _Cell(value_735)
                                                                _stmt_stack[-1].append(value_736)
                                                                value_737 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_736)
                                                                _stmt_stack[-1].append(value_737)
                                                                value_738 = _Cell(value_737)
                                                                _stmt_stack[-1].append(value_738)
                                                                value_739 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_731, value_738)
                                                                _stmt_stack[-1].append(value_739)
                                                                value_740 = _Cell(value_739)
                                                                _stmt_stack[-1].append(value_740)
                                                                value_741 = " "
                                                                value_742 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_741,))
                                                                _stmt_stack[-1].append(value_742)
                                                                value_743 = _Cell(value_742)
                                                                _stmt_stack[-1].append(value_743)
                                                                value_744 = local_t2p_l60_9f8a8b22eb_684
                                                                value_745 = _Cell(value_744)
                                                                _stmt_stack[-1].append(value_745)
                                                                value_746 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_745)
                                                                _stmt_stack[-1].append(value_746)
                                                                value_747 = _Cell(value_746)
                                                                _stmt_stack[-1].append(value_747)
                                                                value_748 = _Cell("verb")
                                                                _stmt_stack[-1].append(value_748)
                                                                value_749 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_747, value_748)
                                                                _stmt_stack[-1].append(value_749)
                                                                value_750 = _Cell(value_749)
                                                                _stmt_stack[-1].append(value_750)
                                                                value_751 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_750)
                                                                _stmt_stack[-1].append(value_751)
                                                                value_752 = _Cell(value_751)
                                                                _stmt_stack[-1].append(value_752)
                                                                value_753 = " "
                                                                value_754 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_753,))
                                                                _stmt_stack[-1].append(value_754)
                                                                value_755 = _Cell(value_754)
                                                                _stmt_stack[-1].append(value_755)
                                                                value_756 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_752, value_755)
                                                                _stmt_stack[-1].append(value_756)
                                                                value_757 = _Cell(value_756)
                                                                _stmt_stack[-1].append(value_757)
                                                                value_758 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_743, value_757)
                                                                _stmt_stack[-1].append(value_758)
                                                                value_759 = _Cell(value_758)
                                                                _stmt_stack[-1].append(value_759)
                                                                value_760 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_740, value_759)
                                                                _stmt_stack[-1].append(value_760)
                                                                value_761 = _Cell(value_760)
                                                                _stmt_stack[-1].append(value_761)
                                                                value_762 = local_t2p_l59_1390630493_680
                                                                value_763 = _Cell(value_762)
                                                                _stmt_stack[-1].append(value_763)
                                                                value_764 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_763)
                                                                _stmt_stack[-1].append(value_764)
                                                                value_765 = _Cell(value_764)
                                                                _stmt_stack[-1].append(value_765)
                                                                value_766 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_765)
                                                                _stmt_stack[-1].append(value_766)
                                                                value_767 = _Cell(value_766)
                                                                _stmt_stack[-1].append(value_767)
                                                                value_768 = ""
                                                                value_769 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_768,))
                                                                _stmt_stack[-1].append(value_769)
                                                                value_770 = _Cell(value_769)
                                                                _stmt_stack[-1].append(value_770)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_771 = local_t2p_l22_ac72df1520_6.get()
                                                                        _stmt_stack[-1].append(value_771)
                                                                        value_772 = _Cell(value_771)
                                                                        _stmt_stack[-1].append(value_772)
                                                                        value_773 = _Cell("minimum")
                                                                        _stmt_stack[-1].append(value_773)
                                                                        value_774 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_772, value_773)
                                                                        _stmt_stack[-1].append(value_774)
                                                                        local_t2p_l62_b3013a9588_774 = value_774
                                                                        _roots.scopes[-1].append(local_t2p_l62_b3013a9588_774)
                                                                    with _roots.heap.statement_context:
                                                                        value_776 = local_t2p_l62_b3013a9588_774
                                                                        value_777 = _Cell(value_776)
                                                                        _stmt_stack[-1].append(value_777)
                                                                        value_778 = "toString"
                                                                        value_779 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_778,))
                                                                        _stmt_stack[-1].append(value_779)
                                                                        value_780 = _Cell(value_779)
                                                                        _stmt_stack[-1].append(value_780)
                                                                        value_781 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_777, value_780)
                                                                        _stmt_stack[-1].append(value_781)
                                                                        local_t2p_l63_db453540ac_781 = value_781
                                                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_781)
                                                                    with _roots.heap.statement_context:
                                                                        value_783 = local_t2p_l62_b3013a9588_774
                                                                        value_784 = _Cell(value_783)
                                                                        _stmt_stack[-1].append(value_784)
                                                                        value_785 = local_t2p_l63_db453540ac_781
                                                                        value_786 = _Cell(value_785)
                                                                        _stmt_stack[-1].append(value_786)
                                                                        value_787 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_784, value_786)
                                                                        _stmt_stack[-1].append(value_787)
                                                                        local_t2p_l64_adcd6ff785_787 = value_787
                                                                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_787)
                                                                    value_789 = local_t2p_l64_adcd6ff785_787
                                                                    value_790 = _Cell(value_789)
                                                                    _stmt_stack[-1].append(value_790)
                                                                    value_791 = local_t2p_l62_b3013a9588_774
                                                                    value_792 = _Cell(value_791)
                                                                    _stmt_stack[-1].append(value_792)
                                                                    value_793 = local_t2p_l63_db453540ac_781
                                                                    value_794 = _Cell(value_793)
                                                                    _stmt_stack[-1].append(value_794)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_795 = _Vector([], 0)
                                                                            local_t2p_l65_f9c133897b_795 = _roots.bind(_Cell(value_795))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_797 = _roots.keep(local_t2p_l65_f9c133897b_795)
                                                                        value_798 = value_797
                                                                    value_799 = _Cell(value_798)
                                                                    _stmt_stack[-1].append(value_799)
                                                                    value_800 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_790, value_792, value_794, value_799)
                                                                    _stmt_stack[-1].append(value_800)
                                                                    value_801 = value_800
                                                                value_802 = _Cell(value_801)
                                                                _stmt_stack[-1].append(value_802)
                                                                value_803 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_802)
                                                                _stmt_stack[-1].append(value_803)
                                                                value_804 = _Cell(value_803)
                                                                _stmt_stack[-1].append(value_804)
                                                                value_805 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_770, value_804)
                                                                _stmt_stack[-1].append(value_805)
                                                                value_806 = _Cell(value_805)
                                                                _stmt_stack[-1].append(value_806)
                                                                value_807 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_767, value_806)
                                                                _stmt_stack[-1].append(value_807)
                                                                value_808 = _Cell(value_807)
                                                                _stmt_stack[-1].append(value_808)
                                                                value_809 = " "
                                                                value_810 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_809,))
                                                                _stmt_stack[-1].append(value_810)
                                                                value_811 = _Cell(value_810)
                                                                _stmt_stack[-1].append(value_811)
                                                                value_812 = local_t2p_l60_9f8a8b22eb_684
                                                                value_813 = _Cell(value_812)
                                                                _stmt_stack[-1].append(value_813)
                                                                value_814 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_813)
                                                                _stmt_stack[-1].append(value_814)
                                                                value_815 = _Cell(value_814)
                                                                _stmt_stack[-1].append(value_815)
                                                                value_816 = _Cell("unit")
                                                                _stmt_stack[-1].append(value_816)
                                                                value_817 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_815, value_816)
                                                                _stmt_stack[-1].append(value_817)
                                                                value_818 = _Cell(value_817)
                                                                _stmt_stack[-1].append(value_818)
                                                                value_819 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_818)
                                                                _stmt_stack[-1].append(value_819)
                                                                value_820 = _Cell(value_819)
                                                                _stmt_stack[-1].append(value_820)
                                                                value_821 = ""
                                                                value_822 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_821,))
                                                                _stmt_stack[-1].append(value_822)
                                                                value_823 = _Cell(value_822)
                                                                _stmt_stack[-1].append(value_823)
                                                                value_824 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_820, value_823)
                                                                _stmt_stack[-1].append(value_824)
                                                                value_825 = _Cell(value_824)
                                                                _stmt_stack[-1].append(value_825)
                                                                value_826 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_811, value_825)
                                                                _stmt_stack[-1].append(value_826)
                                                                value_827 = _Cell(value_826)
                                                                _stmt_stack[-1].append(value_827)
                                                                value_828 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_808, value_827)
                                                                _stmt_stack[-1].append(value_828)
                                                                value_829 = _Cell(value_828)
                                                                _stmt_stack[-1].append(value_829)
                                                                value_830 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_761, value_829)
                                                                _stmt_stack[-1].append(value_830)
                                                                raise _Return(value_830)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_831 = "ზედმეტად პატარა: მოსალოდნელი "
                                                        value_832 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_831,))
                                                        _stmt_stack[-1].append(value_832)
                                                        value_833 = _Cell(value_832)
                                                        _stmt_stack[-1].append(value_833)
                                                        value_834 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_834)
                                                        value_835 = _Cell(value_834)
                                                        _stmt_stack[-1].append(value_835)
                                                        value_836 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_836)
                                                        value_837 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_835, value_836)
                                                        _stmt_stack[-1].append(value_837)
                                                        value_838 = _Cell(value_837)
                                                        _stmt_stack[-1].append(value_838)
                                                        value_839 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_838)
                                                        _stmt_stack[-1].append(value_839)
                                                        value_840 = _Cell(value_839)
                                                        _stmt_stack[-1].append(value_840)
                                                        value_841 = " იყოს "
                                                        value_842 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_841,))
                                                        _stmt_stack[-1].append(value_842)
                                                        value_843 = _Cell(value_842)
                                                        _stmt_stack[-1].append(value_843)
                                                        value_844 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_840, value_843)
                                                        _stmt_stack[-1].append(value_844)
                                                        value_845 = _Cell(value_844)
                                                        _stmt_stack[-1].append(value_845)
                                                        value_846 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_833, value_845)
                                                        _stmt_stack[-1].append(value_846)
                                                        value_847 = _Cell(value_846)
                                                        _stmt_stack[-1].append(value_847)
                                                        value_848 = local_t2p_l59_1390630493_680
                                                        value_849 = _Cell(value_848)
                                                        _stmt_stack[-1].append(value_849)
                                                        value_850 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_849)
                                                        _stmt_stack[-1].append(value_850)
                                                        value_851 = _Cell(value_850)
                                                        _stmt_stack[-1].append(value_851)
                                                        value_852 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_851)
                                                        _stmt_stack[-1].append(value_852)
                                                        value_853 = _Cell(value_852)
                                                        _stmt_stack[-1].append(value_853)
                                                        value_854 = ""
                                                        value_855 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_854,))
                                                        _stmt_stack[-1].append(value_855)
                                                        value_856 = _Cell(value_855)
                                                        _stmt_stack[-1].append(value_856)
                                                        value_857 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_853, value_856)
                                                        _stmt_stack[-1].append(value_857)
                                                        value_858 = _Cell(value_857)
                                                        _stmt_stack[-1].append(value_858)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_859 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_859)
                                                                value_860 = _Cell(value_859)
                                                                _stmt_stack[-1].append(value_860)
                                                                value_861 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_861)
                                                                value_862 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_860, value_861)
                                                                _stmt_stack[-1].append(value_862)
                                                                local_t2p_l66_5e235f308e_862 = value_862
                                                                _roots.scopes[-1].append(local_t2p_l66_5e235f308e_862)
                                                            with _roots.heap.statement_context:
                                                                value_864 = local_t2p_l66_5e235f308e_862
                                                                value_865 = _Cell(value_864)
                                                                _stmt_stack[-1].append(value_865)
                                                                value_866 = "toString"
                                                                value_867 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_866,))
                                                                _stmt_stack[-1].append(value_867)
                                                                value_868 = _Cell(value_867)
                                                                _stmt_stack[-1].append(value_868)
                                                                value_869 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_865, value_868)
                                                                _stmt_stack[-1].append(value_869)
                                                                local_t2p_l67_c324e1f797_869 = value_869
                                                                _roots.scopes[-1].append(local_t2p_l67_c324e1f797_869)
                                                            with _roots.heap.statement_context:
                                                                value_871 = local_t2p_l66_5e235f308e_862
                                                                value_872 = _Cell(value_871)
                                                                _stmt_stack[-1].append(value_872)
                                                                value_873 = local_t2p_l67_c324e1f797_869
                                                                value_874 = _Cell(value_873)
                                                                _stmt_stack[-1].append(value_874)
                                                                value_875 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_872, value_874)
                                                                _stmt_stack[-1].append(value_875)
                                                                local_t2p_l68_7c1e8a52bd_875 = value_875
                                                                _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_875)
                                                            value_877 = local_t2p_l68_7c1e8a52bd_875
                                                            value_878 = _Cell(value_877)
                                                            _stmt_stack[-1].append(value_878)
                                                            value_879 = local_t2p_l66_5e235f308e_862
                                                            value_880 = _Cell(value_879)
                                                            _stmt_stack[-1].append(value_880)
                                                            value_881 = local_t2p_l67_c324e1f797_869
                                                            value_882 = _Cell(value_881)
                                                            _stmt_stack[-1].append(value_882)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_883 = _Vector([], 0)
                                                                    local_t2p_l69_b7c6e616fa_883 = _roots.bind(_Cell(value_883))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_885 = _roots.keep(local_t2p_l69_b7c6e616fa_883)
                                                                value_886 = value_885
                                                            value_887 = _Cell(value_886)
                                                            _stmt_stack[-1].append(value_887)
                                                            value_888 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_878, value_880, value_882, value_887)
                                                            _stmt_stack[-1].append(value_888)
                                                            value_889 = value_888
                                                        value_890 = _Cell(value_889)
                                                        _stmt_stack[-1].append(value_890)
                                                        value_891 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_890)
                                                        _stmt_stack[-1].append(value_891)
                                                        value_892 = _Cell(value_891)
                                                        _stmt_stack[-1].append(value_892)
                                                        value_893 = ""
                                                        value_894 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_893,))
                                                        _stmt_stack[-1].append(value_894)
                                                        value_895 = _Cell(value_894)
                                                        _stmt_stack[-1].append(value_895)
                                                        value_896 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_892, value_895)
                                                        _stmt_stack[-1].append(value_896)
                                                        value_897 = _Cell(value_896)
                                                        _stmt_stack[-1].append(value_897)
                                                        value_898 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_858, value_897)
                                                        _stmt_stack[-1].append(value_898)
                                                        value_899 = _Cell(value_898)
                                                        _stmt_stack[-1].append(value_899)
                                                        value_900 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_847, value_899)
                                                        _stmt_stack[-1].append(value_900)
                                                        raise _Return(value_900)
                                        value_677()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_901 = local_t2p_l24_80c640f929_12
                                    value_902 = value_901 <= 4
                                    if value_902:
                                        def value_903():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_904 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_904)
                                                        value_905 = _Cell(False)
                                                        _stmt_stack[-1].append(value_905)
                                                        value_906 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_904, value_905)
                                                        _stmt_stack[-1].append(value_906)
                                                        local_t2p_l70_df915044d4_906 = value_906
                                                        _roots.scopes[-1].append(local_t2p_l70_df915044d4_906)
                                                    with _roots.heap.statement_context:
                                                        value_908 = local_t2p_l70_df915044d4_906
                                                        value_909 = _Cell(value_908)
                                                        _stmt_stack[-1].append(value_909)
                                                        value_910 = local_t2p_l22_ac72df1520_6.get()
                                                        _stmt_stack[-1].append(value_910)
                                                        value_911 = _Cell(value_910)
                                                        _stmt_stack[-1].append(value_911)
                                                        value_912 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_909, value_911)
                                                    with _roots.heap.statement_context:
                                                        value_913 = local_t2p_l70_df915044d4_906
                                                        value_914 = _Cell(value_913)
                                                        _stmt_stack[-1].append(value_914)
                                                        value_915 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_914)
                                                        _stmt_stack[-1].append(value_915)
                                                        value_916 = _Cell(value_915)
                                                        _stmt_stack[-1].append(value_916)
                                                        value_917 = _Cell("format")
                                                        _stmt_stack[-1].append(value_917)
                                                        value_918 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_916, value_917)
                                                        _stmt_stack[-1].append(value_918)
                                                        value_919 = _Cell(value_918)
                                                        _stmt_stack[-1].append(value_919)
                                                        value_920 = "starts_with"
                                                        value_921 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_920,))
                                                        _stmt_stack[-1].append(value_921)
                                                        value_922 = _Cell(value_921)
                                                        _stmt_stack[-1].append(value_922)
                                                        value_923 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_919, value_922)
                                                        value_924 = value_923
                                                        value_925 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_924,))
                                                        _stmt_stack[-1].append(value_925)
                                                        value_926 = _Cell(value_925)
                                                        _stmt_stack[-1].append(value_926)
                                                        value_927 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_926)
                                                        if value_927:
                                                            with _roots.heap.statement_context:
                                                                value_928 = "არასწორი ველი: უნდა იწყებოდეს \""
                                                                value_929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_928,))
                                                                _stmt_stack[-1].append(value_929)
                                                                value_930 = _Cell(value_929)
                                                                _stmt_stack[-1].append(value_930)
                                                                value_931 = local_t2p_l70_df915044d4_906
                                                                value_932 = _Cell(value_931)
                                                                _stmt_stack[-1].append(value_932)
                                                                value_933 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_932)
                                                                _stmt_stack[-1].append(value_933)
                                                                value_934 = _Cell(value_933)
                                                                _stmt_stack[-1].append(value_934)
                                                                value_935 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_935)
                                                                value_936 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_934, value_935)
                                                                _stmt_stack[-1].append(value_936)
                                                                value_937 = _Cell(value_936)
                                                                _stmt_stack[-1].append(value_937)
                                                                value_938 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_937)
                                                                _stmt_stack[-1].append(value_938)
                                                                value_939 = _Cell(value_938)
                                                                _stmt_stack[-1].append(value_939)
                                                                value_940 = "\"-ით"
                                                                value_941 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_940,))
                                                                _stmt_stack[-1].append(value_941)
                                                                value_942 = _Cell(value_941)
                                                                _stmt_stack[-1].append(value_942)
                                                                value_943 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_939, value_942)
                                                                _stmt_stack[-1].append(value_943)
                                                                value_944 = _Cell(value_943)
                                                                _stmt_stack[-1].append(value_944)
                                                                value_945 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_930, value_944)
                                                                _stmt_stack[-1].append(value_945)
                                                                raise _Return(value_945)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_946 = local_t2p_l70_df915044d4_906
                                                        value_947 = _Cell(value_946)
                                                        _stmt_stack[-1].append(value_947)
                                                        value_948 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_947)
                                                        _stmt_stack[-1].append(value_948)
                                                        value_949 = _Cell(value_948)
                                                        _stmt_stack[-1].append(value_949)
                                                        value_950 = _Cell("format")
                                                        _stmt_stack[-1].append(value_950)
                                                        value_951 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_949, value_950)
                                                        _stmt_stack[-1].append(value_951)
                                                        value_952 = _Cell(value_951)
                                                        _stmt_stack[-1].append(value_952)
                                                        value_953 = "ends_with"
                                                        value_954 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_953,))
                                                        _stmt_stack[-1].append(value_954)
                                                        value_955 = _Cell(value_954)
                                                        _stmt_stack[-1].append(value_955)
                                                        value_956 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_952, value_955)
                                                        value_957 = value_956
                                                        value_958 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_957,))
                                                        _stmt_stack[-1].append(value_958)
                                                        value_959 = _Cell(value_958)
                                                        _stmt_stack[-1].append(value_959)
                                                        value_960 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_959)
                                                        if value_960:
                                                            with _roots.heap.statement_context:
                                                                value_961 = "არასწორი ველი: უნდა მთავრდებოდეს \""
                                                                value_962 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_961,))
                                                                _stmt_stack[-1].append(value_962)
                                                                value_963 = _Cell(value_962)
                                                                _stmt_stack[-1].append(value_963)
                                                                value_964 = local_t2p_l70_df915044d4_906
                                                                value_965 = _Cell(value_964)
                                                                _stmt_stack[-1].append(value_965)
                                                                value_966 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_965)
                                                                _stmt_stack[-1].append(value_966)
                                                                value_967 = _Cell(value_966)
                                                                _stmt_stack[-1].append(value_967)
                                                                value_968 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_968)
                                                                value_969 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_967, value_968)
                                                                _stmt_stack[-1].append(value_969)
                                                                value_970 = _Cell(value_969)
                                                                _stmt_stack[-1].append(value_970)
                                                                value_971 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_970)
                                                                _stmt_stack[-1].append(value_971)
                                                                value_972 = _Cell(value_971)
                                                                _stmt_stack[-1].append(value_972)
                                                                value_973 = "\"-ით"
                                                                value_974 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_973,))
                                                                _stmt_stack[-1].append(value_974)
                                                                value_975 = _Cell(value_974)
                                                                _stmt_stack[-1].append(value_975)
                                                                value_976 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_972, value_975)
                                                                _stmt_stack[-1].append(value_976)
                                                                value_977 = _Cell(value_976)
                                                                _stmt_stack[-1].append(value_977)
                                                                value_978 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_963, value_977)
                                                                _stmt_stack[-1].append(value_978)
                                                                raise _Return(value_978)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_979 = local_t2p_l70_df915044d4_906
                                                        value_980 = _Cell(value_979)
                                                        _stmt_stack[-1].append(value_980)
                                                        value_981 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_980)
                                                        _stmt_stack[-1].append(value_981)
                                                        value_982 = _Cell(value_981)
                                                        _stmt_stack[-1].append(value_982)
                                                        value_983 = _Cell("format")
                                                        _stmt_stack[-1].append(value_983)
                                                        value_984 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_982, value_983)
                                                        _stmt_stack[-1].append(value_984)
                                                        value_985 = _Cell(value_984)
                                                        _stmt_stack[-1].append(value_985)
                                                        value_986 = "includes"
                                                        value_987 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_986,))
                                                        _stmt_stack[-1].append(value_987)
                                                        value_988 = _Cell(value_987)
                                                        _stmt_stack[-1].append(value_988)
                                                        value_989 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_985, value_988)
                                                        value_990 = value_989
                                                        value_991 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_990,))
                                                        _stmt_stack[-1].append(value_991)
                                                        value_992 = _Cell(value_991)
                                                        _stmt_stack[-1].append(value_992)
                                                        value_993 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_992)
                                                        if value_993:
                                                            with _roots.heap.statement_context:
                                                                value_994 = "არასწორი ველი: უნდა შეიცავდეს \""
                                                                value_995 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_994,))
                                                                _stmt_stack[-1].append(value_995)
                                                                value_996 = _Cell(value_995)
                                                                _stmt_stack[-1].append(value_996)
                                                                value_997 = local_t2p_l70_df915044d4_906
                                                                value_998 = _Cell(value_997)
                                                                _stmt_stack[-1].append(value_998)
                                                                value_999 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_998)
                                                                _stmt_stack[-1].append(value_999)
                                                                value_1000 = _Cell(value_999)
                                                                _stmt_stack[-1].append(value_1000)
                                                                value_1001 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_1001)
                                                                value_1002 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1000, value_1001)
                                                                _stmt_stack[-1].append(value_1002)
                                                                value_1003 = _Cell(value_1002)
                                                                _stmt_stack[-1].append(value_1003)
                                                                value_1004 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1003)
                                                                _stmt_stack[-1].append(value_1004)
                                                                value_1005 = _Cell(value_1004)
                                                                _stmt_stack[-1].append(value_1005)
                                                                value_1006 = "\"-ს"
                                                                value_1007 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1006,))
                                                                _stmt_stack[-1].append(value_1007)
                                                                value_1008 = _Cell(value_1007)
                                                                _stmt_stack[-1].append(value_1008)
                                                                value_1009 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1005, value_1008)
                                                                _stmt_stack[-1].append(value_1009)
                                                                value_1010 = _Cell(value_1009)
                                                                _stmt_stack[-1].append(value_1010)
                                                                value_1011 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_996, value_1010)
                                                                _stmt_stack[-1].append(value_1011)
                                                                raise _Return(value_1011)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1012 = local_t2p_l70_df915044d4_906
                                                        value_1013 = _Cell(value_1012)
                                                        _stmt_stack[-1].append(value_1013)
                                                        value_1014 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1013)
                                                        _stmt_stack[-1].append(value_1014)
                                                        value_1015 = _Cell(value_1014)
                                                        _stmt_stack[-1].append(value_1015)
                                                        value_1016 = _Cell("format")
                                                        _stmt_stack[-1].append(value_1016)
                                                        value_1017 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1015, value_1016)
                                                        _stmt_stack[-1].append(value_1017)
                                                        value_1018 = _Cell(value_1017)
                                                        _stmt_stack[-1].append(value_1018)
                                                        value_1019 = "regex"
                                                        value_1020 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1019,))
                                                        _stmt_stack[-1].append(value_1020)
                                                        value_1021 = _Cell(value_1020)
                                                        _stmt_stack[-1].append(value_1021)
                                                        value_1022 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1018, value_1021)
                                                        value_1023 = value_1022
                                                        value_1024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1023,))
                                                        _stmt_stack[-1].append(value_1024)
                                                        value_1025 = _Cell(value_1024)
                                                        _stmt_stack[-1].append(value_1025)
                                                        value_1026 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1025)
                                                        if value_1026:
                                                            with _roots.heap.statement_context:
                                                                value_1027 = "არასწორი ველი: უნდა შეესაბამებოდეს შაბლონს "
                                                                value_1028 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1027,))
                                                                _stmt_stack[-1].append(value_1028)
                                                                value_1029 = _Cell(value_1028)
                                                                _stmt_stack[-1].append(value_1029)
                                                                value_1030 = local_t2p_l70_df915044d4_906
                                                                value_1031 = _Cell(value_1030)
                                                                _stmt_stack[-1].append(value_1031)
                                                                value_1032 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1031)
                                                                _stmt_stack[-1].append(value_1032)
                                                                value_1033 = _Cell(value_1032)
                                                                _stmt_stack[-1].append(value_1033)
                                                                value_1034 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_1034)
                                                                value_1035 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1033, value_1034)
                                                                _stmt_stack[-1].append(value_1035)
                                                                value_1036 = _Cell(value_1035)
                                                                _stmt_stack[-1].append(value_1036)
                                                                value_1037 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1036)
                                                                _stmt_stack[-1].append(value_1037)
                                                                value_1038 = _Cell(value_1037)
                                                                _stmt_stack[-1].append(value_1038)
                                                                value_1039 = ""
                                                                value_1040 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1039,))
                                                                _stmt_stack[-1].append(value_1040)
                                                                value_1041 = _Cell(value_1040)
                                                                _stmt_stack[-1].append(value_1041)
                                                                value_1042 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1038, value_1041)
                                                                _stmt_stack[-1].append(value_1042)
                                                                value_1043 = _Cell(value_1042)
                                                                _stmt_stack[-1].append(value_1043)
                                                                value_1044 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1029, value_1043)
                                                                _stmt_stack[-1].append(value_1044)
                                                                raise _Return(value_1044)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1045 = "არასწორი "
                                                        value_1046 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1045,))
                                                        _stmt_stack[-1].append(value_1046)
                                                        value_1047 = _Cell(value_1046)
                                                        _stmt_stack[-1].append(value_1047)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1048 = local_t2p_l17_abcbcd630c_1.get()
                                                                _stmt_stack[-1].append(value_1048)
                                                                value_1049 = _Cell(value_1048)
                                                                _stmt_stack[-1].append(value_1049)
                                                                value_1050 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1049)
                                                                _stmt_stack[-1].append(value_1050)
                                                                value_1051 = _Cell(value_1050)
                                                                _stmt_stack[-1].append(value_1051)
                                                                value_1052 = local_t2p_l70_df915044d4_906
                                                                value_1053 = _Cell(value_1052)
                                                                _stmt_stack[-1].append(value_1053)
                                                                value_1054 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1053)
                                                                _stmt_stack[-1].append(value_1054)
                                                                value_1055 = _Cell(value_1054)
                                                                _stmt_stack[-1].append(value_1055)
                                                                value_1056 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1056)
                                                                value_1057 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1055, value_1056)
                                                                _stmt_stack[-1].append(value_1057)
                                                                value_1058 = _Cell(value_1057)
                                                                _stmt_stack[-1].append(value_1058)
                                                                value_1059 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1051, value_1058)
                                                                _stmt_stack[-1].append(value_1059)
                                                                local_t2p_l71_410ee583b3_1059 = value_1059
                                                                _roots.scopes[-1].append(local_t2p_l71_410ee583b3_1059)
                                                            value_1061 = local_t2p_l71_410ee583b3_1059
                                                            value_1062 = value_1061.tag
                                                            value_1063 = value_1062 == 0
                                                            value_1064 = value_1063
                                                            if not value_1063:
                                                                value_1065 = local_t2p_l71_410ee583b3_1059
                                                                value_1066 = value_1065.tag
                                                                value_1067 = value_1066 == 1
                                                                value_1064 = value_1067
                                                            if value_1064:
                                                                value_1069 = local_t2p_l22_ac72df1520_6.get()
                                                                _stmt_stack[-1].append(value_1069)
                                                                value_1070 = _Cell(value_1069)
                                                                _stmt_stack[-1].append(value_1070)
                                                                value_1071 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1071)
                                                                value_1072 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1070, value_1071)
                                                                _stmt_stack[-1].append(value_1072)
                                                                value_1068 = value_1072
                                                            else:
                                                                value_1073 = local_t2p_l71_410ee583b3_1059
                                                                value_1068 = value_1073
                                                            value_1074 = _roots.keep(value_1068)
                                                        value_1075 = _Cell(value_1074)
                                                        _stmt_stack[-1].append(value_1075)
                                                        value_1076 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1075)
                                                        _stmt_stack[-1].append(value_1076)
                                                        value_1077 = _Cell(value_1076)
                                                        _stmt_stack[-1].append(value_1077)
                                                        value_1078 = ""
                                                        value_1079 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1078,))
                                                        _stmt_stack[-1].append(value_1079)
                                                        value_1080 = _Cell(value_1079)
                                                        _stmt_stack[-1].append(value_1080)
                                                        value_1081 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1077, value_1080)
                                                        _stmt_stack[-1].append(value_1081)
                                                        value_1082 = _Cell(value_1081)
                                                        _stmt_stack[-1].append(value_1082)
                                                        value_1083 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1047, value_1082)
                                                        _stmt_stack[-1].append(value_1083)
                                                        raise _Return(value_1083)
                                        value_903()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1084 = local_t2p_l24_80c640f929_12
                                    value_1085 = value_1084 <= 5
                                    if value_1085:
                                        def value_1086():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1087 = "არასწორი რიცხვი: უნდა იყოს "
                                                value_1088 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1087,))
                                                _stmt_stack[-1].append(value_1088)
                                                value_1089 = _Cell(value_1088)
                                                _stmt_stack[-1].append(value_1089)
                                                value_1090 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1090)
                                                value_1091 = _Cell(value_1090)
                                                _stmt_stack[-1].append(value_1091)
                                                value_1092 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1092)
                                                value_1093 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1091, value_1092)
                                                _stmt_stack[-1].append(value_1093)
                                                value_1094 = _Cell(value_1093)
                                                _stmt_stack[-1].append(value_1094)
                                                value_1095 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1094)
                                                _stmt_stack[-1].append(value_1095)
                                                value_1096 = _Cell(value_1095)
                                                _stmt_stack[-1].append(value_1096)
                                                value_1097 = "-ის ჯერადი"
                                                value_1098 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1097,))
                                                _stmt_stack[-1].append(value_1098)
                                                value_1099 = _Cell(value_1098)
                                                _stmt_stack[-1].append(value_1099)
                                                value_1100 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1096, value_1099)
                                                _stmt_stack[-1].append(value_1100)
                                                value_1101 = _Cell(value_1100)
                                                _stmt_stack[-1].append(value_1101)
                                                value_1102 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1089, value_1101)
                                                _stmt_stack[-1].append(value_1102)
                                                raise _Return(value_1102)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1086()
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
                                    value_1103 = local_t2p_l24_80c640f929_12
                                    value_1104 = value_1103 <= 6
                                    if value_1104:
                                        def value_1105():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            with _roots.heap.statement_context:
                                                value_1106 = "უცნობი გასაღებ"
                                                value_1107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1106,))
                                                _stmt_stack[-1].append(value_1107)
                                                value_1108 = _Cell(value_1107)
                                                _stmt_stack[-1].append(value_1108)
                                                value_1109 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1109)
                                                value_1110 = _Cell(value_1109)
                                                _stmt_stack[-1].append(value_1110)
                                                value_1111 = _Cell("keys")
                                                _stmt_stack[-1].append(value_1111)
                                                value_1112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1110, value_1111)
                                                _stmt_stack[-1].append(value_1112)
                                                value_1113 = _Cell(value_1112)
                                                _stmt_stack[-1].append(value_1113)
                                                value_1114 = _Cell("length")
                                                _stmt_stack[-1].append(value_1114)
                                                value_1115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1113, value_1114)
                                                _stmt_stack[-1].append(value_1115)
                                                value_1116 = _Cell(value_1115)
                                                _stmt_stack[-1].append(value_1116)
                                                value_1117 = 1.0
                                                value_1118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1117,))
                                                _stmt_stack[-1].append(value_1118)
                                                value_1119 = _Cell(value_1118)
                                                _stmt_stack[-1].append(value_1119)
                                                value_1120 = _Cell("Gt")
                                                _stmt_stack[-1].append(value_1120)
                                                value_1121 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1116, value_1119, value_1120)
                                                value_1122 = value_1121
                                                value_1123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1122,))
                                                _stmt_stack[-1].append(value_1123)
                                                value_1124 = _Cell(value_1123)
                                                _stmt_stack[-1].append(value_1124)
                                                value_1125 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1124)
                                                if value_1125:
                                                    value_1127 = "ები"
                                                    value_1128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1127,))
                                                    _stmt_stack[-1].append(value_1128)
                                                    value_1126 = value_1128
                                                else:
                                                    value_1129 = "ი"
                                                    value_1130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1129,))
                                                    _stmt_stack[-1].append(value_1130)
                                                    value_1126 = value_1130
                                                value_1131 = _Cell(value_1126)
                                                _stmt_stack[-1].append(value_1131)
                                                value_1132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1131)
                                                _stmt_stack[-1].append(value_1132)
                                                value_1133 = _Cell(value_1132)
                                                _stmt_stack[-1].append(value_1133)
                                                value_1134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1108, value_1133)
                                                _stmt_stack[-1].append(value_1134)
                                                value_1135 = _Cell(value_1134)
                                                _stmt_stack[-1].append(value_1135)
                                                value_1136 = ": "
                                                value_1137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1136,))
                                                _stmt_stack[-1].append(value_1137)
                                                value_1138 = _Cell(value_1137)
                                                _stmt_stack[-1].append(value_1138)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1139 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_1139)
                                                        value_1140 = _Cell(value_1139)
                                                        _stmt_stack[-1].append(value_1140)
                                                        value_1141 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1140)
                                                        _stmt_stack[-1].append(value_1141)
                                                        local_t2p_l72_8a8b358134_1141 = value_1141
                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_1141)
                                                    with _roots.heap.statement_context:
                                                        value_1143 = local_t2p_l72_8a8b358134_1141
                                                        value_1144 = _Cell(value_1143)
                                                        _stmt_stack[-1].append(value_1144)
                                                        value_1145 = "joinValues"
                                                        value_1146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1145,))
                                                        _stmt_stack[-1].append(value_1146)
                                                        value_1147 = _Cell(value_1146)
                                                        _stmt_stack[-1].append(value_1147)
                                                        value_1148 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1144, value_1147)
                                                        _stmt_stack[-1].append(value_1148)
                                                        local_t2p_l73_0c46b7f83c_1148 = value_1148
                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_1148)
                                                    with _roots.heap.statement_context:
                                                        value_1150 = local_t2p_l72_8a8b358134_1141
                                                        value_1151 = _Cell(value_1150)
                                                        _stmt_stack[-1].append(value_1151)
                                                        value_1152 = local_t2p_l73_0c46b7f83c_1148
                                                        value_1153 = _Cell(value_1152)
                                                        _stmt_stack[-1].append(value_1153)
                                                        value_1154 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1151, value_1153)
                                                        _stmt_stack[-1].append(value_1154)
                                                        local_t2p_l74_dfd2936577_1154 = value_1154
                                                        _roots.scopes[-1].append(local_t2p_l74_dfd2936577_1154)
                                                    value_1156 = local_t2p_l74_dfd2936577_1154
                                                    value_1157 = _Cell(value_1156)
                                                    _stmt_stack[-1].append(value_1157)
                                                    value_1158 = local_t2p_l72_8a8b358134_1141
                                                    value_1159 = _Cell(value_1158)
                                                    _stmt_stack[-1].append(value_1159)
                                                    value_1160 = local_t2p_l73_0c46b7f83c_1148
                                                    value_1161 = _Cell(value_1160)
                                                    _stmt_stack[-1].append(value_1161)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1162 = local_t2p_l22_ac72df1520_6.get()
                                                            _stmt_stack[-1].append(value_1162)
                                                            value_1163 = _Cell(value_1162)
                                                            _stmt_stack[-1].append(value_1163)
                                                            value_1164 = _Cell("keys")
                                                            _stmt_stack[-1].append(value_1164)
                                                            value_1165 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1163, value_1164)
                                                            _stmt_stack[-1].append(value_1165)
                                                            value_1166 = _Cell(value_1165)
                                                            _stmt_stack[-1].append(value_1166)
                                                            value_1167 = ", "
                                                            value_1168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1167,))
                                                            _stmt_stack[-1].append(value_1168)
                                                            value_1169 = _Cell(value_1168)
                                                            _stmt_stack[-1].append(value_1169)
                                                            value_1170 = _roots.keep(_Vector([value_1166, value_1169], 2))
                                                            local_t2p_l75_8904cfc5f1_1170 = _roots.bind(_Cell(value_1170))
                                                        value_1172 = _roots.keep(local_t2p_l75_8904cfc5f1_1170)
                                                        value_1173 = value_1172
                                                    value_1174 = _Cell(value_1173)
                                                    _stmt_stack[-1].append(value_1174)
                                                    value_1175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1157, value_1159, value_1161, value_1174)
                                                    _stmt_stack[-1].append(value_1175)
                                                    value_1176 = value_1175
                                                value_1177 = _Cell(value_1176)
                                                _stmt_stack[-1].append(value_1177)
                                                value_1178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1177)
                                                _stmt_stack[-1].append(value_1178)
                                                value_1179 = _Cell(value_1178)
                                                _stmt_stack[-1].append(value_1179)
                                                value_1180 = ""
                                                value_1181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1180,))
                                                _stmt_stack[-1].append(value_1181)
                                                value_1182 = _Cell(value_1181)
                                                _stmt_stack[-1].append(value_1182)
                                                value_1183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1179, value_1182)
                                                _stmt_stack[-1].append(value_1183)
                                                value_1184 = _Cell(value_1183)
                                                _stmt_stack[-1].append(value_1184)
                                                value_1185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1138, value_1184)
                                                _stmt_stack[-1].append(value_1185)
                                                value_1186 = _Cell(value_1185)
                                                _stmt_stack[-1].append(value_1186)
                                                value_1187 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1135, value_1186)
                                                _stmt_stack[-1].append(value_1187)
                                                raise _Return(value_1187)
                                        value_1105()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1188 = local_t2p_l24_80c640f929_12
                                    value_1189 = value_1188 <= 7
                                    if value_1189:
                                        def value_1190():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1191 = "არასწორი გასაღები "
                                                value_1192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1191,))
                                                _stmt_stack[-1].append(value_1192)
                                                value_1193 = _Cell(value_1192)
                                                _stmt_stack[-1].append(value_1193)
                                                value_1194 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1194)
                                                value_1195 = _Cell(value_1194)
                                                _stmt_stack[-1].append(value_1195)
                                                value_1196 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1196)
                                                value_1197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1195, value_1196)
                                                _stmt_stack[-1].append(value_1197)
                                                value_1198 = _Cell(value_1197)
                                                _stmt_stack[-1].append(value_1198)
                                                value_1199 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1198)
                                                _stmt_stack[-1].append(value_1199)
                                                value_1200 = _Cell(value_1199)
                                                _stmt_stack[-1].append(value_1200)
                                                value_1201 = "-ში"
                                                value_1202 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1201,))
                                                _stmt_stack[-1].append(value_1202)
                                                value_1203 = _Cell(value_1202)
                                                _stmt_stack[-1].append(value_1203)
                                                value_1204 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1200, value_1203)
                                                _stmt_stack[-1].append(value_1204)
                                                value_1205 = _Cell(value_1204)
                                                _stmt_stack[-1].append(value_1205)
                                                value_1206 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1193, value_1205)
                                                _stmt_stack[-1].append(value_1206)
                                                raise _Return(value_1206)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1190()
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
                                    value_1207 = local_t2p_l24_80c640f929_12
                                    value_1208 = value_1207 <= 8
                                    if value_1208:
                                        def value_1209():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1210 = "არასწორი შეყვანა"
                                                value_1211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1210,))
                                                _stmt_stack[-1].append(value_1211)
                                                raise _Return(value_1211)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1209()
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
                                    value_1212 = local_t2p_l24_80c640f929_12
                                    value_1213 = value_1212 <= 9
                                    if value_1213:
                                        def value_1214():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1215 = "არასწორი მნიშვნელობა "
                                                value_1216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1215,))
                                                _stmt_stack[-1].append(value_1216)
                                                value_1217 = _Cell(value_1216)
                                                _stmt_stack[-1].append(value_1217)
                                                value_1218 = local_t2p_l22_ac72df1520_6.get()
                                                _stmt_stack[-1].append(value_1218)
                                                value_1219 = _Cell(value_1218)
                                                _stmt_stack[-1].append(value_1219)
                                                value_1220 = _Cell("origin")
                                                _stmt_stack[-1].append(value_1220)
                                                value_1221 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1219, value_1220)
                                                _stmt_stack[-1].append(value_1221)
                                                value_1222 = _Cell(value_1221)
                                                _stmt_stack[-1].append(value_1222)
                                                value_1223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1222)
                                                _stmt_stack[-1].append(value_1223)
                                                value_1224 = _Cell(value_1223)
                                                _stmt_stack[-1].append(value_1224)
                                                value_1225 = "-ში"
                                                value_1226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1225,))
                                                _stmt_stack[-1].append(value_1226)
                                                value_1227 = _Cell(value_1226)
                                                _stmt_stack[-1].append(value_1227)
                                                value_1228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1224, value_1227)
                                                _stmt_stack[-1].append(value_1228)
                                                value_1229 = _Cell(value_1228)
                                                _stmt_stack[-1].append(value_1229)
                                                value_1230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1217, value_1229)
                                                _stmt_stack[-1].append(value_1230)
                                                raise _Return(value_1230)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1214()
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
                                    value_1231 = local_t2p_l24_80c640f929_12
                                    value_1232 = value_1231 <= 10
                                    if value_1232:
                                        def value_1233():
                                            nonlocal local_t2p_l24_80c640f929_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1234 = "არასწორი შეყვანა"
                                                value_1235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1234,))
                                                _stmt_stack[-1].append(value_1235)
                                                raise _Return(value_1235)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1233()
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
                            except _Thrown as value_15:
                                if value_15.type_key == "_exception_094e23aab6f819":
                                    with _roots.heap.scope_context:
                                        local_t2p_l76_7abea40ec6_1235 = _roots.bind(_Cell(value_15.value))
                                else:
                                    raise
                        except BaseException as value_15:
                            value_14 = value_15
                        if not isinstance(value_14, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_14):
                                    pass
                            except BaseException as value_15:
                                value_14 = value_15
                        if value_14 is not None:
                            raise value_14
            _stmt_stack.append([])
            try:
                value_1237 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1237)
                raise _Return(value_1237)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679(state, local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5, local_t2p_l83_8862fa430a_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679 = True
    with state._heap.frame(state, (local_t2p_l77_93acd82ba8_0, local_t2p_l78_74f2c69a00_1, local_t2p_l79_e582939d8a_2, local_t2p_l80_57d75c6e32_3, local_t2p_l81_ac80d6242e_4, local_t2p_l82_620cd159b2_5, local_t2p_l83_8862fa430a_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l77_93acd82ba8_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l78_74f2c69a00_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l79_e582939d8a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l83_8862fa430a_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l80_57d75c6e32_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l81_ac80d6242e_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l83_8862fa430a_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_c680fa80bb(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b7c53eecfa = False
def fn____npm_cache_packages_e149b34141797f1bdf_b7c53eecfa(state, local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b7c53eecfa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7c53eecfa, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7c53eecfa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b7c53eecfa = True
    with state._heap.frame(state, (local_t2p_l84_b80febd6a6_0, local_t2p_l85_d19e62c43f_1, local_t2p_l86_e42fdd540d_2,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_4 = _Cell("getSizing")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_4, value_5)
                _stmt_stack[-1].append(value_6)
                local_t2p_l87_b8501ed3b0_6 = value_6
                _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l87_b8501ed3b0_6
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_9, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = _Cell("Sizable")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l88_53a4f681e3_15 = value_15
                _roots.scopes[-1].append(local_t2p_l88_53a4f681e3_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = _Cell("FormatDictionary")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(False)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                local_t2p_l89_8ab40717a2_19 = value_19
                _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_19)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_21 = _Cell("TypeDictionary")
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(False)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                local_t2p_l90_7eadb0def4_23 = value_23
                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_23)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_25 = local_t2p_l87_b8501ed3b0_6
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell("getSizing")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(1.0)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(True)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l88_53a4f681e3_15
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                def value_34(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_35 = capture0.get()
                        value_36 = _Cell(value_35)
                        return value_34(value_36)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_786a4fd8ff), (state, capture0,))
                value_37 = _roots.keep(value_34(value_33))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_27, value_28, value_29, value_30, value_31, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_26, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_42 = local_t2p_l88_53a4f681e3_15
                value_43 = _Cell(value_42)
                _stmt_stack[-1].append(value_43)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_44 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l91_73f9084c56_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l91_73f9084c56_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_46 = local_t2p_l91_73f9084c56_44
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = _Cell("string")
                        _stmt_stack[-1].append(value_48)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_49 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_49)
                                local_t2p_l92_887e886a3b_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l92_887e886a3b_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("unit")
                                _stmt_stack[-1].append(value_53)
                                value_54 = "სიმბოლო"
                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                                _stmt_stack[-1].append(value_55)
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_52, value_53, value_56)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_58 = local_t2p_l92_887e886a3b_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell("verb")
                                _stmt_stack[-1].append(value_60)
                                value_61 = "უნდა შეიცავდეს"
                                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                _stmt_stack[-1].append(value_62)
                                value_63 = _Cell(value_62)
                                _stmt_stack[-1].append(value_63)
                                value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_59, value_60, value_63)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_65 = local_t2p_l92_887e886a3b_49
                            value_66 = value_65
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_47, value_48, value_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_69 = local_t2p_l91_73f9084c56_44
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = _Cell("file")
                        _stmt_stack[-1].append(value_71)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_72)
                                local_t2p_l93_bae8f70828_72 = value_72
                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_72)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_74 = local_t2p_l93_bae8f70828_72
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("unit")
                                _stmt_stack[-1].append(value_76)
                                value_77 = "ბაიტი"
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
                                value_81 = local_t2p_l93_bae8f70828_72
                                value_82 = _Cell(value_81)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("verb")
                                _stmt_stack[-1].append(value_83)
                                value_84 = "უნდა შეიცავდეს"
                                value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                _stmt_stack[-1].append(value_85)
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_82, value_83, value_86)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = local_t2p_l93_bae8f70828_72
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_90)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_92 = local_t2p_l91_73f9084c56_44
                        value_93 = _Cell(value_92)
                        _stmt_stack[-1].append(value_93)
                        value_94 = _Cell("array")
                        _stmt_stack[-1].append(value_94)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_95 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_95)
                                local_t2p_l94_457d2acd90_95 = value_95
                                _roots.scopes[-1].append(local_t2p_l94_457d2acd90_95)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_97 = local_t2p_l94_457d2acd90_95
                                value_98 = _Cell(value_97)
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell("unit")
                                _stmt_stack[-1].append(value_99)
                                value_100 = "ელემენტი"
                                value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                                _stmt_stack[-1].append(value_101)
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_98, value_99, value_102)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_104 = local_t2p_l94_457d2acd90_95
                                value_105 = _Cell(value_104)
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell("verb")
                                _stmt_stack[-1].append(value_106)
                                value_107 = "უნდა შეიცავდეს"
                                value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                                _stmt_stack[-1].append(value_108)
                                value_109 = _Cell(value_108)
                                _stmt_stack[-1].append(value_109)
                                value_110 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_105, value_106, value_109)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_111 = local_t2p_l94_457d2acd90_95
                            value_112 = value_111
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_93, value_94, value_113)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_115 = local_t2p_l91_73f9084c56_44
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("set")
                        _stmt_stack[-1].append(value_117)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_118 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_118)
                                local_t2p_l95_83189293b8_118 = value_118
                                _roots.scopes[-1].append(local_t2p_l95_83189293b8_118)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_120 = local_t2p_l95_83189293b8_118
                                value_121 = _Cell(value_120)
                                _stmt_stack[-1].append(value_121)
                                value_122 = _Cell("unit")
                                _stmt_stack[-1].append(value_122)
                                value_123 = "ელემენტი"
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_121, value_122, value_125)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_127 = local_t2p_l95_83189293b8_118
                                value_128 = _Cell(value_127)
                                _stmt_stack[-1].append(value_128)
                                value_129 = _Cell("verb")
                                _stmt_stack[-1].append(value_129)
                                value_130 = "უნდა შეიცავდეს"
                                value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                                _stmt_stack[-1].append(value_131)
                                value_132 = _Cell(value_131)
                                _stmt_stack[-1].append(value_132)
                                value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_128, value_129, value_132)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_134 = local_t2p_l95_83189293b8_118
                            value_135 = value_134
                        value_136 = _Cell(value_135)
                        _stmt_stack[-1].append(value_136)
                        value_137 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_116, value_117, value_136)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l91_73f9084c56_44
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = _Cell("map")
                        _stmt_stack[-1].append(value_140)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_141 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_141)
                                local_t2p_l96_15cb31a92e_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_141)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_143 = local_t2p_l96_15cb31a92e_141
                                value_144 = _Cell(value_143)
                                _stmt_stack[-1].append(value_144)
                                value_145 = _Cell("unit")
                                _stmt_stack[-1].append(value_145)
                                value_146 = "ელემენტი"
                                value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                _stmt_stack[-1].append(value_147)
                                value_148 = _Cell(value_147)
                                _stmt_stack[-1].append(value_148)
                                value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_144, value_145, value_148)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_150 = local_t2p_l96_15cb31a92e_141
                                value_151 = _Cell(value_150)
                                _stmt_stack[-1].append(value_151)
                                value_152 = _Cell("verb")
                                _stmt_stack[-1].append(value_152)
                                value_153 = "უნდა შეიცავდეს"
                                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_151, value_152, value_155)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_157 = local_t2p_l96_15cb31a92e_141
                            value_158 = value_157
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_139, value_140, value_159)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_161 = local_t2p_l91_73f9084c56_44
                    value_162 = value_161
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_43, value_163)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_165 = local_t2p_l89_8ab40717a2_19
                value_166 = _Cell(value_165)
                _stmt_stack[-1].append(value_166)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_167 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l97_710aa6b62f_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_167)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_169 = local_t2p_l97_710aa6b62f_167
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = _Cell("regex")
                        _stmt_stack[-1].append(value_171)
                        value_172 = "შეყვანა"
                        value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_172,))
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_170, value_171, value_174)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_176 = local_t2p_l97_710aa6b62f_167
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("email")
                        _stmt_stack[-1].append(value_178)
                        value_179 = "ელ-ფოსტის მისამართი"
                        value_180 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_179,))
                        _stmt_stack[-1].append(value_180)
                        value_181 = _Cell(value_180)
                        _stmt_stack[-1].append(value_181)
                        value_182 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_177, value_178, value_181)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_183 = local_t2p_l97_710aa6b62f_167
                        value_184 = _Cell(value_183)
                        _stmt_stack[-1].append(value_184)
                        value_185 = _Cell("url")
                        _stmt_stack[-1].append(value_185)
                        value_186 = "URL"
                        value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                        _stmt_stack[-1].append(value_187)
                        value_188 = _Cell(value_187)
                        _stmt_stack[-1].append(value_188)
                        value_189 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_184, value_185, value_188)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_190 = local_t2p_l97_710aa6b62f_167
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = _Cell("emoji")
                        _stmt_stack[-1].append(value_192)
                        value_193 = "ემოჯი"
                        value_194 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_193,))
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_191, value_192, value_195)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_197 = local_t2p_l97_710aa6b62f_167
                        value_198 = _Cell(value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell("uuid")
                        _stmt_stack[-1].append(value_199)
                        value_200 = "UUID"
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_200,))
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_198, value_199, value_202)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_204 = local_t2p_l97_710aa6b62f_167
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_206)
                        value_207 = "UUIDv4"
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
                    _stmt_stack.append([])
                    try:
                        value_211 = local_t2p_l97_710aa6b62f_167
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_213)
                        value_214 = "UUIDv6"
                        value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                        _stmt_stack[-1].append(value_215)
                        value_216 = _Cell(value_215)
                        _stmt_stack[-1].append(value_216)
                        value_217 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_212, value_213, value_216)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_218 = local_t2p_l97_710aa6b62f_167
                        value_219 = _Cell(value_218)
                        _stmt_stack[-1].append(value_219)
                        value_220 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_220)
                        value_221 = "nanoid"
                        value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                        _stmt_stack[-1].append(value_222)
                        value_223 = _Cell(value_222)
                        _stmt_stack[-1].append(value_223)
                        value_224 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_219, value_220, value_223)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_225 = local_t2p_l97_710aa6b62f_167
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = _Cell("guid")
                        _stmt_stack[-1].append(value_227)
                        value_228 = "GUID"
                        value_229 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_228,))
                        _stmt_stack[-1].append(value_229)
                        value_230 = _Cell(value_229)
                        _stmt_stack[-1].append(value_230)
                        value_231 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_226, value_227, value_230)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_232 = local_t2p_l97_710aa6b62f_167
                        value_233 = _Cell(value_232)
                        _stmt_stack[-1].append(value_233)
                        value_234 = _Cell("cuid")
                        _stmt_stack[-1].append(value_234)
                        value_235 = "cuid"
                        value_236 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_235,))
                        _stmt_stack[-1].append(value_236)
                        value_237 = _Cell(value_236)
                        _stmt_stack[-1].append(value_237)
                        value_238 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_233, value_234, value_237)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_239 = local_t2p_l97_710aa6b62f_167
                        value_240 = _Cell(value_239)
                        _stmt_stack[-1].append(value_240)
                        value_241 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_241)
                        value_242 = "cuid2"
                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                        _stmt_stack[-1].append(value_243)
                        value_244 = _Cell(value_243)
                        _stmt_stack[-1].append(value_244)
                        value_245 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_240, value_241, value_244)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_246 = local_t2p_l97_710aa6b62f_167
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = _Cell("ulid")
                        _stmt_stack[-1].append(value_248)
                        value_249 = "ULID"
                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                        _stmt_stack[-1].append(value_250)
                        value_251 = _Cell(value_250)
                        _stmt_stack[-1].append(value_251)
                        value_252 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_247, value_248, value_251)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_253 = local_t2p_l97_710aa6b62f_167
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = _Cell("xid")
                        _stmt_stack[-1].append(value_255)
                        value_256 = "XID"
                        value_257 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_256,))
                        _stmt_stack[-1].append(value_257)
                        value_258 = _Cell(value_257)
                        _stmt_stack[-1].append(value_258)
                        value_259 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_254, value_255, value_258)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_260 = local_t2p_l97_710aa6b62f_167
                        value_261 = _Cell(value_260)
                        _stmt_stack[-1].append(value_261)
                        value_262 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_262)
                        value_263 = "KSUID"
                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(value_264)
                        _stmt_stack[-1].append(value_265)
                        value_266 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_261, value_262, value_265)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_267 = local_t2p_l97_710aa6b62f_167
                        value_268 = _Cell(value_267)
                        _stmt_stack[-1].append(value_268)
                        value_269 = _Cell("datetime")
                        _stmt_stack[-1].append(value_269)
                        value_270 = "თარიღი-დრო"
                        value_271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_270,))
                        _stmt_stack[-1].append(value_271)
                        value_272 = _Cell(value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_268, value_269, value_272)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_274 = local_t2p_l97_710aa6b62f_167
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        value_276 = _Cell("date")
                        _stmt_stack[-1].append(value_276)
                        value_277 = "თარიღი"
                        value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                        _stmt_stack[-1].append(value_278)
                        value_279 = _Cell(value_278)
                        _stmt_stack[-1].append(value_279)
                        value_280 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_275, value_276, value_279)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_281 = local_t2p_l97_710aa6b62f_167
                        value_282 = _Cell(value_281)
                        _stmt_stack[-1].append(value_282)
                        value_283 = _Cell("time")
                        _stmt_stack[-1].append(value_283)
                        value_284 = "დრო"
                        value_285 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_284,))
                        _stmt_stack[-1].append(value_285)
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_282, value_283, value_286)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_288 = local_t2p_l97_710aa6b62f_167
                        value_289 = _Cell(value_288)
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell("duration")
                        _stmt_stack[-1].append(value_290)
                        value_291 = "ხანგრძლივობა"
                        value_292 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_291,))
                        _stmt_stack[-1].append(value_292)
                        value_293 = _Cell(value_292)
                        _stmt_stack[-1].append(value_293)
                        value_294 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_289, value_290, value_293)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_295 = local_t2p_l97_710aa6b62f_167
                        value_296 = _Cell(value_295)
                        _stmt_stack[-1].append(value_296)
                        value_297 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_297)
                        value_298 = "IPv4 მისამართი"
                        value_299 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_298,))
                        _stmt_stack[-1].append(value_299)
                        value_300 = _Cell(value_299)
                        _stmt_stack[-1].append(value_300)
                        value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_296, value_297, value_300)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_302 = local_t2p_l97_710aa6b62f_167
                        value_303 = _Cell(value_302)
                        _stmt_stack[-1].append(value_303)
                        value_304 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_304)
                        value_305 = "IPv6 მისამართი"
                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                        _stmt_stack[-1].append(value_306)
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_303, value_304, value_307)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_309 = local_t2p_l97_710aa6b62f_167
                        value_310 = _Cell(value_309)
                        _stmt_stack[-1].append(value_310)
                        value_311 = _Cell("mac")
                        _stmt_stack[-1].append(value_311)
                        value_312 = "MAC მისამართი"
                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                        _stmt_stack[-1].append(value_313)
                        value_314 = _Cell(value_313)
                        _stmt_stack[-1].append(value_314)
                        value_315 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_310, value_311, value_314)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_316 = local_t2p_l97_710aa6b62f_167
                        value_317 = _Cell(value_316)
                        _stmt_stack[-1].append(value_317)
                        value_318 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_318)
                        value_319 = "IPv4 დიაპაზონი"
                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                        _stmt_stack[-1].append(value_320)
                        value_321 = _Cell(value_320)
                        _stmt_stack[-1].append(value_321)
                        value_322 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_317, value_318, value_321)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_323 = local_t2p_l97_710aa6b62f_167
                        value_324 = _Cell(value_323)
                        _stmt_stack[-1].append(value_324)
                        value_325 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_325)
                        value_326 = "IPv6 დიაპაზონი"
                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                        _stmt_stack[-1].append(value_327)
                        value_328 = _Cell(value_327)
                        _stmt_stack[-1].append(value_328)
                        value_329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_324, value_325, value_328)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_330 = local_t2p_l97_710aa6b62f_167
                        value_331 = _Cell(value_330)
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell("base64")
                        _stmt_stack[-1].append(value_332)
                        value_333 = "base64-კოდირებული ველი"
                        value_334 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_333,))
                        _stmt_stack[-1].append(value_334)
                        value_335 = _Cell(value_334)
                        _stmt_stack[-1].append(value_335)
                        value_336 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_331, value_332, value_335)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_337 = local_t2p_l97_710aa6b62f_167
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = _Cell("base64url")
                        _stmt_stack[-1].append(value_339)
                        value_340 = "base64url-კოდირებული ველი"
                        value_341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_340,))
                        _stmt_stack[-1].append(value_341)
                        value_342 = _Cell(value_341)
                        _stmt_stack[-1].append(value_342)
                        value_343 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_338, value_339, value_342)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_344 = local_t2p_l97_710aa6b62f_167
                        value_345 = _Cell(value_344)
                        _stmt_stack[-1].append(value_345)
                        value_346 = _Cell("json_string")
                        _stmt_stack[-1].append(value_346)
                        value_347 = "JSON ველი"
                        value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                        _stmt_stack[-1].append(value_348)
                        value_349 = _Cell(value_348)
                        _stmt_stack[-1].append(value_349)
                        value_350 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_345, value_346, value_349)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_351 = local_t2p_l97_710aa6b62f_167
                        value_352 = _Cell(value_351)
                        _stmt_stack[-1].append(value_352)
                        value_353 = _Cell("e164")
                        _stmt_stack[-1].append(value_353)
                        value_354 = "E.164 ნომერი"
                        value_355 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_354,))
                        _stmt_stack[-1].append(value_355)
                        value_356 = _Cell(value_355)
                        _stmt_stack[-1].append(value_356)
                        value_357 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_352, value_353, value_356)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_358 = local_t2p_l97_710aa6b62f_167
                        value_359 = _Cell(value_358)
                        _stmt_stack[-1].append(value_359)
                        value_360 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_360)
                        value_361 = "საკრედიტო ბარათის ნომერი"
                        value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                        _stmt_stack[-1].append(value_362)
                        value_363 = _Cell(value_362)
                        _stmt_stack[-1].append(value_363)
                        value_364 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_359, value_360, value_363)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_365 = local_t2p_l97_710aa6b62f_167
                        value_366 = _Cell(value_365)
                        _stmt_stack[-1].append(value_366)
                        value_367 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_367)
                        value_368 = "ვალუტის კოდი"
                        value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(value_369)
                        _stmt_stack[-1].append(value_370)
                        value_371 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_366, value_367, value_370)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_372 = local_t2p_l97_710aa6b62f_167
                        value_373 = _Cell(value_372)
                        _stmt_stack[-1].append(value_373)
                        value_374 = _Cell("iban")
                        _stmt_stack[-1].append(value_374)
                        value_375 = "IBAN"
                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                        _stmt_stack[-1].append(value_376)
                        value_377 = _Cell(value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_373, value_374, value_377)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_379 = local_t2p_l97_710aa6b62f_167
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        value_381 = _Cell("jwt")
                        _stmt_stack[-1].append(value_381)
                        value_382 = "JWT"
                        value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                        _stmt_stack[-1].append(value_383)
                        value_384 = _Cell(value_383)
                        _stmt_stack[-1].append(value_384)
                        value_385 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_380, value_381, value_384)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_386 = local_t2p_l97_710aa6b62f_167
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_388)
                        value_389 = "შეყვანა"
                        value_390 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_389,))
                        _stmt_stack[-1].append(value_390)
                        value_391 = _Cell(value_390)
                        _stmt_stack[-1].append(value_391)
                        value_392 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_387, value_388, value_391)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_393 = local_t2p_l97_710aa6b62f_167
                    value_394 = value_393
                value_395 = _Cell(value_394)
                _stmt_stack[-1].append(value_395)
                value_396 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_166, value_395)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_397 = local_t2p_l90_7eadb0def4_23
                value_398 = _Cell(value_397)
                _stmt_stack[-1].append(value_398)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_399 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_399)
                        local_t2p_l98_fb80d8a83a_399 = value_399
                        _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_399)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_401 = local_t2p_l98_fb80d8a83a_399
                        value_402 = _Cell(value_401)
                        _stmt_stack[-1].append(value_402)
                        value_403 = _Cell("nan")
                        _stmt_stack[-1].append(value_403)
                        value_404 = "NaN"
                        value_405 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_404,))
                        _stmt_stack[-1].append(value_405)
                        value_406 = _Cell(value_405)
                        _stmt_stack[-1].append(value_406)
                        value_407 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_402, value_403, value_406)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_408 = local_t2p_l98_fb80d8a83a_399
                        value_409 = _Cell(value_408)
                        _stmt_stack[-1].append(value_409)
                        value_410 = _Cell("number")
                        _stmt_stack[-1].append(value_410)
                        value_411 = "რიცხვი"
                        value_412 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_411,))
                        _stmt_stack[-1].append(value_412)
                        value_413 = _Cell(value_412)
                        _stmt_stack[-1].append(value_413)
                        value_414 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_409, value_410, value_413)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_415 = local_t2p_l98_fb80d8a83a_399
                        value_416 = _Cell(value_415)
                        _stmt_stack[-1].append(value_416)
                        value_417 = _Cell("string")
                        _stmt_stack[-1].append(value_417)
                        value_418 = "ველი"
                        value_419 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_418,))
                        _stmt_stack[-1].append(value_419)
                        value_420 = _Cell(value_419)
                        _stmt_stack[-1].append(value_420)
                        value_421 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_416, value_417, value_420)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_422 = local_t2p_l98_fb80d8a83a_399
                        value_423 = _Cell(value_422)
                        _stmt_stack[-1].append(value_423)
                        value_424 = _Cell("boolean")
                        _stmt_stack[-1].append(value_424)
                        value_425 = "ბულეანი"
                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_425,))
                        _stmt_stack[-1].append(value_426)
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_423, value_424, value_427)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_429 = local_t2p_l98_fb80d8a83a_399
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = _Cell("function")
                        _stmt_stack[-1].append(value_431)
                        value_432 = "ფუნქცია"
                        value_433 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_432,))
                        _stmt_stack[-1].append(value_433)
                        value_434 = _Cell(value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_430, value_431, value_434)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_436 = local_t2p_l98_fb80d8a83a_399
                        value_437 = _Cell(value_436)
                        _stmt_stack[-1].append(value_437)
                        value_438 = _Cell("array")
                        _stmt_stack[-1].append(value_438)
                        value_439 = "მასივი"
                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                        _stmt_stack[-1].append(value_440)
                        value_441 = _Cell(value_440)
                        _stmt_stack[-1].append(value_441)
                        value_442 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_437, value_438, value_441)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_443 = local_t2p_l98_fb80d8a83a_399
                    value_444 = value_443
                value_445 = _Cell(value_444)
                _stmt_stack[-1].append(value_445)
                value_446 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_398, value_445)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_447 = _Cell("")
                _stmt_stack[-1].append(value_447)
                value_448 = _Cell(1.0)
                _stmt_stack[-1].append(value_448)
                value_449 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = TypeDictionary[issue.expected] ?? issue.expected;\n                const receivedType = util.parsedType(issue.input);\n                const received = TypeDictionary[receivedType] ?? receivedType;\n                if (/^[A-Z]/.test(issue.expected)) {\n                    return `არასწორი შეყვანა: მოსალოდნელი instanceof ${issue.expected}, მიღებული ${received}`;\n                }\n                return `არასწორი შეყვანა: მოსალოდნელი ${expected}, მიღებული ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `არასწორი შეყვანა: მოსალოდნელი ${util.stringifyPrimitive(issue.values[0])}`;\n                return `არასწორი ვარიანტი: მოსალოდნელია ერთ-ერთი ${util.joinValues(issue.values, \"|\")}-დან`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `ზედმეტად დიდი: მოსალოდნელი ${issue.origin ?? \"მნიშვნელობა\"} ${sizing.verb} ${adj}${issue.maximum.toString()} ${sizing.unit}`;\n                return `ზედმეტად დიდი: მოსალოდნელი ${issue.origin ?? \"მნიშვნელობა\"} იყოს ${adj}${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `ზედმეტად პატარა: მოსალოდნელი ${issue.origin} ${sizing.verb} ${adj}${issue.minimum.toString()} ${sizing.unit}`;\n                }\n                return `ზედმეტად პატარა: მოსალოდნელი ${issue.origin} იყოს ${adj}${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\") {\n                    return `არასწორი ველი: უნდა იწყებოდეს \"${_issue.prefix}\"-ით`;\n                }\n                if (_issue.format === \"ends_with\")\n                    return `არასწორი ველი: უნდა მთავრდებოდეს \"${_issue.suffix}\"-ით`;\n                if (_issue.format === \"includes\")\n                    return `არასწორი ველი: უნდა შეიცავდეს \"${_issue.includes}\"-ს`;\n                if (_issue.format === \"regex\")\n                    return `არასწორი ველი: უნდა შეესაბამებოდეს შაბლონს ${_issue.pattern}`;\n                return `არასწორი ${FormatDictionary[_issue.format] ?? issue.format}`;\n            }\n            case \"not_multiple_of\":\n                return `არასწორი რიცხვი: უნდა იყოს ${issue.divisor}-ის ჯერადი`;\n            case \"unrecognized_keys\":\n                return `უცნობი გასაღებ${issue.keys.length > 1 ? \"ები\" : \"ი\"}: ${util.joinValues(issue.keys, \", \")}`;\n            case \"invalid_key\":\n                return `არასწორი გასაღები ${issue.origin}-ში`;\n            case \"invalid_union\":\n                return \"არასწორი შეყვანა\";\n            case \"invalid_element\":\n                return `არასწორი მნიშვნელობა ${issue.origin}-ში`;\n            default:\n                return `არასწორი შეყვანა`;\n        }\n    }")
                _stmt_stack[-1].append(value_449)
                value_450 = _Cell(False)
                _stmt_stack[-1].append(value_450)
                value_451 = _Cell(True)
                _stmt_stack[-1].append(value_451)
                value_452 = local_t2p_l87_b8501ed3b0_6
                value_453 = _Cell(value_452)
                _stmt_stack[-1].append(value_453)
                value_454 = local_t2p_l89_8ab40717a2_19
                value_455 = _Cell(value_454)
                _stmt_stack[-1].append(value_455)
                value_456 = local_t2p_l90_7eadb0def4_23
                value_457 = _Cell(value_456)
                _stmt_stack[-1].append(value_457)
                def value_458(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_459 = capture0.get()
                        value_460 = _Cell(value_459)
                        value_461 = capture1.get()
                        value_462 = _Cell(value_461)
                        value_463 = capture2.get()
                        value_464 = _Cell(value_463)
                        return value_458(value_460, value_462, value_464)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_2d80d8d679), (state, capture0, capture1, capture2,))
                value_465 = _roots.keep(value_458(value_453, value_455, value_457))
                value_466 = _Cell(value_465)
                _stmt_stack[-1].append(value_466)
                value_467 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_447, value_448, value_449, value_450, value_451, value_466)
                _stmt_stack[-1].append(value_467)
                _roots.operands[0].append(value_467)
                return value_467
            except (_Return, _Thrown) as _stmt_error:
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
                value_468 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_468)
                return value_468
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_00fade6b01(state, local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_00fade6b01"
    with state._heap.frame(state, (local_t2p_l99_92f082e013_0, local_t2p_l100_b145b592de_1, local_t2p_l101_11840e347f_2, local_t2p_l102_cfdbf1cea5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l102_cfdbf1cea5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l99_92f082e013_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l100_b145b592de_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_b7c53eecfa(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe945a0aa = False
def fn____npm_cache_packages_e149b34141797f1bdf_0fe945a0aa(state, local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0fe945a0aa"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe945a0aa, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe945a0aa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fe945a0aa = True
    with state._heap.frame(state, (local_t2p_l103_c6600a5705_0, local_t2p_l104_7e36effbcb_1, local_t2p_l105_94afa48e74_2, local_t2p_l106_ce297db04e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_5)
                        local_t2p_l107_4e12ac27c8_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l107_4e12ac27c8_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l107_4e12ac27c8_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_5c8fa4c6fc.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("error")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        with _roots.heap.scope_context:
                            try:
                                value_17 = _Vector([], 0)
                                local_t2p_l108_d9cd7b3475_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l108_d9cd7b3475_17)
                            value_20 = value_19
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("error")
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(True)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_14, value_16, value_21, value_22, value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_8, value_9, value_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l107_4e12ac27c8_5
                    value_28 = value_27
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
            try:
                value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_29)
                return value_29
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_1b376f7207(state, local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b376f7207"
    with state._heap.frame(state, (local_t2p_l109_9cb708f1bd_0, local_t2p_l110_ea352cdc7a_1, local_t2p_l111_90fcc95819_2, local_t2p_l112_d2555c70f0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l112_d2555c70f0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l109_9cb708f1bd_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l110_ea352cdc7a_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l111_90fcc95819_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_0fe945a0aa(state, value_6, value_8, value_10, value_12)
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

def fn____npm_cache_packages_e149b34141797f1bdf_c8d5a2a239(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8d5a2a239"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_79308df218(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_79308df218"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_5d2a22590b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cb93ca8b80 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cb93ca8b80(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cb93ca8b80"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb93ca8b80, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb93ca8b80:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cb93ca8b80 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_671378a6ba), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_d2ea3c280b), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_0733a09359.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3a323e6ae8), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_586ef47886(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_586ef47886, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_586ef47886), (state, ))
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
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fde8a86c35 = False
def fn____npm_cache_packages_e149b34141797f1bdf_fde8a86c35(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fde8a86c35"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde8a86c35, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde8a86c35:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fde8a86c35 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("error")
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_738b0900ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_738b0900ee(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_738b0900ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_738b0900ee, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_738b0900ee:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_738b0900ee = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("default")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(0.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function () {\n    return {\n        localeError: error(),\n    };\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_1b376f7207(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_1b376f7207, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_1b376f7207), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleFunctionCell_60_051d96bf6b(state, value_1, value_11)
                _stmt_stack[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e4f63d4c = False
def fn____npm_cache_packages_e149b34141797f1bdf_a9e4f63d4c(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a9e4f63d4c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e4f63d4c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e4f63d4c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a9e4f63d4c = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_d0a533c7f2(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d0a533c7f2"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_cb93ca8b80(state)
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
