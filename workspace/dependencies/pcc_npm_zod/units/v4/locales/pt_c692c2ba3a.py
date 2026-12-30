# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
class Type____npm_cache_packages_e149b34141797f1bdf_de35da0cd0(_FlatEnum):
    "Source enumeration: t2p_u5f5f5f6e706d5f63616368655f7061636b616765735f65313439623334313431373937663162646637313831653536653330363637613335336563336538356230653735383563373836393266323430373165653733633131646333623634616133646261343031626362323736646438336535656337623861353137396634376466323138323331363032306330383866643438345f7061636b6167655f76345f6c6f63616c65735f70745f6a73_s7432705f7377697463685f627265616b5f33333734"
    __slots__ = ()
Type____npm_cache_packages_e149b34141797f1bdf_de35da0cd0._empty_0 = Type____npm_cache_packages_e149b34141797f1bdf_de35da0cd0(0, ())

_linked_fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb = False
def fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_4c63edd4d9.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell("error")
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell(0.0)
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell("() => {\n    const Sizable = {\n        string: { unit: \"caracteres\" },\n        file: { unit: \"bytes\" },\n        array: { unit: \"elementos\" },\n        set: { unit: \"elementos\" },\n        map: { unit: \"entradas\" },\n    };\n    function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }\n    const FormatDictionary = {\n        regex: \"a entrada\",\n        email: \"o endereço de e-mail\",\n        url: \"o URL\",\n        emoji: \"o emoji\",\n        uuid: \"o UUID\",\n        uuidv4: \"o UUIDv4\",\n        uuidv6: \"o UUIDv6\",\n        nanoid: \"o nanoid\",\n        guid: \"o GUID\",\n        cuid: \"o cuid\",\n        cuid2: \"o cuid2\",\n        ulid: \"o ULID\",\n        xid: \"o XID\",\n        ksuid: \"o KSUID\",\n        datetime: \"a data e hora ISO\",\n        date: \"a data ISO\",\n        time: \"a hora ISO\",\n        duration: \"a duração ISO\",\n        ipv4: \"o endereço IPv4\",\n        ipv6: \"o endereço IPv6\",\n        mac: \"o endereço MAC\",\n        cidrv4: \"o intervalo de endereços IPv4\",\n        cidrv6: \"o intervalo de endereços IPv6\",\n        base64: \"o texto codificado em base64\",\n        base64url: \"o texto codificado em base64url\",\n        json_string: \"o texto JSON\",\n        e164: \"o número E.164\",\n        credit_card: \"o número de cartão de crédito\",\n        currency_code: \"o código de moeda\",\n        iban: \"o IBAN\",\n        jwt: \"o JWT\",\n        template_literal: \"a entrada\",\n    };\n    const Gender = {\n        masculine: { definite: \"o\", indefinite: \"um\" },\n        feminine: { definite: \"a\", indefinite: \"uma\" },\n    };\n    const TypeDictionary = {\n        string: { name: \"texto\", articles: Gender.masculine },\n        number: { name: \"número\", articles: Gender.masculine },\n        int: { name: \"número inteiro\", articles: Gender.masculine },\n        boolean: { name: \"valor booleano\", articles: Gender.masculine },\n        bigint: { name: \"número bigint\", articles: Gender.masculine },\n        symbol: { name: \"símbolo\", articles: Gender.masculine },\n        undefined: { name: 'valor \"undefined\"', articles: Gender.masculine },\n        null: { name: 'valor \"nulo\"', articles: Gender.masculine },\n        never: { name: 'valor \"never\"', articles: Gender.masculine },\n        void: { name: 'valor \"void\"', articles: Gender.masculine },\n        date: { name: \"data\", articles: Gender.feminine },\n        array: { name: \"vetor\", articles: Gender.masculine },\n        object: { name: \"objeto\", articles: Gender.masculine },\n        tuple: { name: \"tuplo\", articles: Gender.masculine },\n        record: { name: \"registo\", articles: Gender.masculine },\n        map: { name: \"mapa\", articles: Gender.masculine },\n        set: { name: \"conjunto\", articles: Gender.masculine },\n        file: { name: \"ficheiro\", articles: Gender.masculine },\n        nonoptional: { name: \"valor não opcional\", articles: Gender.masculine },\n        nan: { name: 'valor \"NaN\"', articles: Gender.masculine }, // Compatibility: \"nan\" -> \"NaN\" for display\n        function: { name: \"função\", articles: Gender.feminine },\n    };\n    function translateOriginWithArticle(type, articleType) {\n        const translatedValue = TypeDictionary[type] ?? { name: `valor \"${type}\"`, articles: Gender.masculine };\n        return `${translatedValue.articles[articleType]} ${translatedValue.name}`;\n    }\n    return (issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = translateOriginWithArticle(issue.expected, \"indefinite\");\n                const receivedType = util.parsedType(issue.input);\n                const received = translateOriginWithArticle(receivedType, \"indefinite\");\n                return `Entrada inválida: esperava ${expected}, recebeu ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Entrada inválida: esperava ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Opção inválida: esperava uma das seguintes opções: ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Demasiado grande: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} tivesse ${adj} ${issue.maximum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                return `Demasiado grande: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} fosse ${adj} ${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Demasiado pequeno: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} tivesse ${adj} ${issue.minimum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                }\n                return `Demasiado pequeno: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} fosse ${adj} ${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Texto inválido: deve começar por \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Texto inválido: deve terminar em \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Texto inválido: deve incluir \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Texto inválido: deve corresponder ao padrão ${_issue.pattern}`;\n                return `Formato d${FormatDictionary[_issue.format] ?? issue.format} inválido`;\n            }\n            case \"not_multiple_of\":\n                return `Número inválido: deve ser múltiplo de ${issue.divisor}`;\n            case \"unrecognized_keys\": {\n                const plural = issue.keys.length > 1 ? \"s\" : \"\";\n                return `Chave${plural} inválida${plural}: ${util.joinValues(issue.keys, \", \")}`;\n            }\n            case \"invalid_key\":\n                return `Entrada inválida n${translateOriginWithArticle(issue.origin, \"definite\")}`;\n            case \"invalid_union\":\n                if (issue.options && Array.isArray(issue.options) && issue.options.length > 0) {\n                    const opts = issue.options.map((o) => `'${o}'`).join(\" | \");\n                    return `Valor de discriminação inválido. Esperava ${opts}`;\n                }\n                return \"Entrada inválida\";\n            case \"invalid_element\":\n                return `Entrada inválida n${translateOriginWithArticle(issue.origin, \"definite\")}`;\n            default:\n                return `Entrada inválida`;\n        }\n    };\n}")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(True)
                _stmt_stack[-1].append(value_7)
                def value_8():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_a91b0365f5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_8()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_a91b0365f5, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_a91b0365f5), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a = False
def fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3726c02720 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3726c02720(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3726c02720"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3726c02720, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3726c02720:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3726c02720 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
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
                value_4 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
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
                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_82f054657e = False
def fn____npm_cache_packages_e149b34141797f1bdf_82f054657e(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_82f054657e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_82f054657e, unit_5f1acd6a945c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_82f054657e:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_82f054657e = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("default")
                _stmt_stack[-1].append(value_1)
                value_2 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("t2p_default_export_value")
                _stmt_stack[-1].append(value_4)
                def value_5():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_b1727c9948(state)
                    def clone():
                        return value_5()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_b1727c9948, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_b1727c9948), (state, ))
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

def fn____npm_cache_packages_e149b34141797f1bdf_01197823f1(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_01197823f1"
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bc539dc502 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bc539dc502(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bc539dc502"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc539dc502, unit_27fa1200fdb8
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc539dc502:
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bc539dc502 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_616ab7f336 = False
def fn____npm_cache_packages_e149b34141797f1bdf_616ab7f336(state, local_t2p_l4_683efe3e44_0, local_t2p_l5_b0cb50bf84_1, local_t2p_l6_67104717c4_2, local_t2p_l7_cf2c831fd4_3, local_t2p_l8_73d7c64049_4, local_t2p_l9_48b1474cb7_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_616ab7f336"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_616ab7f336, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_616ab7f336:
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_616ab7f336 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e = False
def fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e(state, local_t2p_l11_3de17e38ad_0, local_t2p_l12_ce5cecb714_1, local_t2p_l13_7c5e0b83ce_2, local_t2p_l14_1e0578a88a_3, local_t2p_l15_c11a0aeb31_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e = True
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
                value_21 = fn____npm_cache_packages_e149b34141797f1bdf_616ab7f336(state, value_7, value_9, value_11, value_13, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffe8f48c2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_7ffe8f48c2(state, local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6, local_t2p_l23_70c7383ef8_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_7ffe8f48c2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffe8f48c2, unit_3d0c4d3b503e, unit_978244ecfe9e, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffe8f48c2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_7ffe8f48c2 = True
    with state._heap.frame(state, (local_t2p_l16_0ee134e0ea_0, local_t2p_l17_abcbcd630c_1, local_t2p_l18_8601e4b9fd_2, local_t2p_l19_4c1a73dcb3_3, local_t2p_l20_414de710bd_4, local_t2p_l21_5df930dc86_5, local_t2p_l22_ac72df1520_6, local_t2p_l23_70c7383ef8_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("translatedValue")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l24_80c640f929_11 = value_11
                _roots.scopes[-1].append(local_t2p_l24_80c640f929_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l24_80c640f929_11
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l17_abcbcd630c_1.get()
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = local_t2p_l22_ac72df1520_6.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_18, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l25_e68f9c066f_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l25_e68f9c066f_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l25_e68f9c066f_21
                    value_24 = value_23.tag
                    value_25 = value_24 == 0
                    value_26 = value_25
                    if not value_25:
                        value_27 = local_t2p_l25_e68f9c066f_21
                        value_28 = value_27.tag
                        value_29 = value_28 == 1
                        value_26 = value_29
                    if value_26:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_31 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_31)
                                local_t2p_l26_3953cfda15_31 = value_31
                                _roots.scopes[-1].append(local_t2p_l26_3953cfda15_31)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_33 = local_t2p_l26_3953cfda15_31
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("name")
                                _stmt_stack[-1].append(value_35)
                                value_36 = "valor \""
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = local_t2p_l22_ac72df1520_6.get()
                                _stmt_stack[-1].append(value_39)
                                value_40 = _Cell(value_39)
                                _stmt_stack[-1].append(value_40)
                                value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_40)
                                _stmt_stack[-1].append(value_41)
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = "\""
                                value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(value_44)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_42, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell(value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_34, value_35, value_49)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l26_3953cfda15_31
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = _Cell("articles")
                                _stmt_stack[-1].append(value_53)
                                value_54 = local_t2p_l16_0ee134e0ea_0.get()
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = _Cell(value_56)
                                _stmt_stack[-1].append(value_57)
                                value_58 = _Cell("masculine")
                                _stmt_stack[-1].append(value_58)
                                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = _Cell(value_59)
                                _stmt_stack[-1].append(value_60)
                                value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_52, value_53, value_60)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_62 = local_t2p_l26_3953cfda15_31
                            value_63 = value_62
                        value_30 = value_63
                    else:
                        value_64 = local_t2p_l25_e68f9c066f_21
                        value_30 = value_64
                    value_65 = _roots.keep(value_30)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_14, value_66)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_68 = ""
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = local_t2p_l24_80c640f929_11
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell("articles")
                _stmt_stack[-1].append(value_75)
                value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = local_t2p_l23_70c7383ef8_7.get()
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_77, value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_81)
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_70, value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = _Cell(value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = " "
                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                _stmt_stack[-1].append(value_87)
                value_88 = _Cell(value_87)
                _stmt_stack[-1].append(value_88)
                value_89 = local_t2p_l24_80c640f929_11
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell(value_91)
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell("name")
                _stmt_stack[-1].append(value_93)
                value_94 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_92, value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_95)
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = ""
                value_99 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_98,))
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_97, value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = _Cell(value_101)
                _stmt_stack[-1].append(value_102)
                value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_88, value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_85, value_104)
                _stmt_stack[-1].append(value_105)
                _roots.operands[0].append(value_105)
                return value_105
            except (_Return, _Thrown) as _stmt_error:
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
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_106)
                return value_106
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_978078c813 = False
def fn____npm_cache_packages_e149b34141797f1bdf_978078c813(state, local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_978078c813"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_978078c813, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_978078c813:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_978078c813 = True
    with state._heap.frame(state, (local_t2p_l27_bbe1d21ecf_0, local_t2p_l28_fa5f01525c_1, local_t2p_l29_4c5d1997b2_2, local_t2p_l30_f4b3324412_3, local_t2p_l31_c45a39a612_4, local_t2p_l32_adacdc6612_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l27_bbe1d21ecf_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l28_fa5f01525c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l32_adacdc6612_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l29_4c5d1997b2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l30_f4b3324412_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l31_c45a39a612_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l32_adacdc6612_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l32_adacdc6612_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = fn____npm_cache_packages_e149b34141797f1bdf_7ffe8f48c2(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d6c39f26a5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d6c39f26a5(state, local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d6c39f26a5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6c39f26a5, unit_978244ecfe9e, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6c39f26a5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d6c39f26a5 = True
    with state._heap.frame(state, (local_t2p_l33_2273933e52_0, local_t2p_l34_ff37ecc8ca_1, local_t2p_l35_b2aa569bbd_2, local_t2p_l36_817f2a98e4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = "'"
                value_6 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_5,))
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l36_817f2a98e4_3.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "'"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_11, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_7, value_16)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0(state, local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0 = True
    with state._heap.frame(state, (local_t2p_l37_91a9f6584d_0, local_t2p_l38_1ba6fabe56_1, local_t2p_l39_f5e4bdac94_2, local_t2p_l40_8779ef86a9_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l40_8779ef86a9_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l37_91a9f6584d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l38_1ba6fabe56_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l40_8779ef86a9_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = fn____npm_cache_packages_e149b34141797f1bdf_d6c39f26a5(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_02102f5a69 = False
def fn____npm_cache_packages_e149b34141797f1bdf_02102f5a69(state, local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l47_e24738c294_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_02102f5a69"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_02102f5a69, unit_232313f05355, unit_27fa1200fdb8, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_02102f5a69:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_02102f5a69 = True
    with state._heap.frame(state, (local_t2p_l41_2e65edf862_0, local_t2p_l42_cf6373f4d7_1, local_t2p_l43_afdf41e8b9_2, local_t2p_l44_98e87f3811_3, local_t2p_l45_43479e4ff3_4, local_t2p_l46_1d7e83e9bb_5, local_t2p_l47_e24738c294_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l47_e24738c294_6.get()
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("code")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l48_6e13c3f6c3_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_11)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l49_dfa465f779_12 = 11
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
                                    value_16 = local_t2p_l49_dfa465f779_12
                                    value_17 = value_16 == 11
                                    value_18 = value_17
                                    if value_17:
                                        value_19 = local_t2p_l48_6e13c3f6c3_11
                                        value_20 = "invalid_type"
                                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = _storage._equal_e18b50ad06c684(value_19, value_21)
                                        value_18 = value_22
                                    if value_18:
                                        def value_23():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 0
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
                                    value_24 = local_t2p_l49_dfa465f779_12
                                    value_25 = value_24 == 11
                                    value_26 = value_25
                                    if value_25:
                                        value_27 = local_t2p_l48_6e13c3f6c3_11
                                        value_28 = "invalid_value"
                                        value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                                        _stmt_stack[-1].append(value_29)
                                        value_30 = _storage._equal_e18b50ad06c684(value_27, value_29)
                                        value_26 = value_30
                                    if value_26:
                                        def value_31():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 1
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
                                    value_32 = local_t2p_l49_dfa465f779_12
                                    value_33 = value_32 == 11
                                    value_34 = value_33
                                    if value_33:
                                        value_35 = local_t2p_l48_6e13c3f6c3_11
                                        value_36 = "too_big"
                                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = _storage._equal_e18b50ad06c684(value_35, value_37)
                                        value_34 = value_38
                                    if value_34:
                                        def value_39():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 2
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
                                    value_40 = local_t2p_l49_dfa465f779_12
                                    value_41 = value_40 == 11
                                    value_42 = value_41
                                    if value_41:
                                        value_43 = local_t2p_l48_6e13c3f6c3_11
                                        value_44 = "too_small"
                                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                                        _stmt_stack[-1].append(value_45)
                                        value_46 = _storage._equal_e18b50ad06c684(value_43, value_45)
                                        value_42 = value_46
                                    if value_42:
                                        def value_47():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 3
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
                                    value_48 = local_t2p_l49_dfa465f779_12
                                    value_49 = value_48 == 11
                                    value_50 = value_49
                                    if value_49:
                                        value_51 = local_t2p_l48_6e13c3f6c3_11
                                        value_52 = "invalid_format"
                                        value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                                        _stmt_stack[-1].append(value_53)
                                        value_54 = _storage._equal_e18b50ad06c684(value_51, value_53)
                                        value_50 = value_54
                                    if value_50:
                                        def value_55():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 4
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
                                    value_56 = local_t2p_l49_dfa465f779_12
                                    value_57 = value_56 == 11
                                    value_58 = value_57
                                    if value_57:
                                        value_59 = local_t2p_l48_6e13c3f6c3_11
                                        value_60 = "not_multiple_of"
                                        value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                                        _stmt_stack[-1].append(value_61)
                                        value_62 = _storage._equal_e18b50ad06c684(value_59, value_61)
                                        value_58 = value_62
                                    if value_58:
                                        def value_63():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 5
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
                                    value_64 = local_t2p_l49_dfa465f779_12
                                    value_65 = value_64 == 11
                                    value_66 = value_65
                                    if value_65:
                                        value_67 = local_t2p_l48_6e13c3f6c3_11
                                        value_68 = "unrecognized_keys"
                                        value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                                        _stmt_stack[-1].append(value_69)
                                        value_70 = _storage._equal_e18b50ad06c684(value_67, value_69)
                                        value_66 = value_70
                                    if value_66:
                                        def value_71():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 6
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
                                    value_72 = local_t2p_l49_dfa465f779_12
                                    value_73 = value_72 == 11
                                    value_74 = value_73
                                    if value_73:
                                        value_75 = local_t2p_l48_6e13c3f6c3_11
                                        value_76 = "invalid_key"
                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                        _stmt_stack[-1].append(value_77)
                                        value_78 = _storage._equal_e18b50ad06c684(value_75, value_77)
                                        value_74 = value_78
                                    if value_74:
                                        def value_79():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 7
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
                                    value_80 = local_t2p_l49_dfa465f779_12
                                    value_81 = value_80 == 11
                                    value_82 = value_81
                                    if value_81:
                                        value_83 = local_t2p_l48_6e13c3f6c3_11
                                        value_84 = "invalid_union"
                                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                                        _stmt_stack[-1].append(value_85)
                                        value_86 = _storage._equal_e18b50ad06c684(value_83, value_85)
                                        value_82 = value_86
                                    if value_82:
                                        def value_87():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 8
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
                                    value_88 = local_t2p_l49_dfa465f779_12
                                    value_89 = value_88 == 11
                                    value_90 = value_89
                                    if value_89:
                                        value_91 = local_t2p_l48_6e13c3f6c3_11
                                        value_92 = "invalid_element"
                                        value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_92,))
                                        _stmt_stack[-1].append(value_93)
                                        value_94 = _storage._equal_e18b50ad06c684(value_91, value_93)
                                        value_90 = value_94
                                    if value_90:
                                        def value_95():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 9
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
                                    value_96 = local_t2p_l49_dfa465f779_12
                                    value_97 = value_96 == 11
                                    if value_97:
                                        def value_98():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            try:
                                                local_t2p_l49_dfa465f779_12 = 10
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
                                    value_99 = local_t2p_l49_dfa465f779_12
                                    value_100 = value_99 <= 0
                                    if value_100:
                                        def value_101():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_102 = _Cell("expected")
                                                        _stmt_stack[-1].append(value_102)
                                                        value_103 = _Cell(False)
                                                        _stmt_stack[-1].append(value_103)
                                                        value_104 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_102, value_103)
                                                        _stmt_stack[-1].append(value_104)
                                                        local_t2p_l50_a93244f920_104 = value_104
                                                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_104)
                                                    with _roots.heap.statement_context:
                                                        value_106 = _Cell("receivedType")
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = _Cell(False)
                                                        _stmt_stack[-1].append(value_107)
                                                        value_108 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_106, value_107)
                                                        _stmt_stack[-1].append(value_108)
                                                        local_t2p_l51_495981ac44_108 = value_108
                                                        _roots.scopes[-1].append(local_t2p_l51_495981ac44_108)
                                                    with _roots.heap.statement_context:
                                                        value_110 = _Cell("received")
                                                        _stmt_stack[-1].append(value_110)
                                                        value_111 = _Cell(False)
                                                        _stmt_stack[-1].append(value_111)
                                                        value_112 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_110, value_111)
                                                        _stmt_stack[-1].append(value_112)
                                                        local_t2p_l52_4223434bf1_112 = value_112
                                                        _roots.scopes[-1].append(local_t2p_l52_4223434bf1_112)
                                                    with _roots.heap.statement_context:
                                                        value_114 = local_t2p_l50_a93244f920_104
                                                        value_115 = _Cell(value_114)
                                                        _stmt_stack[-1].append(value_115)
                                                        value_116 = local_t2p_l43_afdf41e8b9_2.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_117)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = _Cell(value_118)
                                                        _stmt_stack[-1].append(value_119)
                                                        value_120 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_120)
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_122 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_122)
                                                                value_123 = _Cell(value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = _Cell("expected")
                                                                _stmt_stack[-1].append(value_124)
                                                                value_125 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_123, value_124)
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = "indefinite"
                                                                value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                                                                _stmt_stack[-1].append(value_128)
                                                                value_129 = _Cell(value_128)
                                                                _stmt_stack[-1].append(value_129)
                                                                value_130 = _roots.keep(_Vector([value_126, value_129], 2))
                                                                local_t2p_l53_5fc9cb59f5_130 = _roots.bind(_Cell(value_130))
                                                            value_132 = _roots.keep(local_t2p_l53_5fc9cb59f5_130)
                                                            value_133 = value_132
                                                        value_134 = _Cell(value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        value_135 = _Cell("translateOriginWithArticle")
                                                        _stmt_stack[-1].append(value_135)
                                                        value_136 = _Cell(True)
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_119, value_121, value_134, value_135, value_136)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = _Cell(value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_115, value_138)
                                                    with _roots.heap.statement_context:
                                                        value_140 = local_t2p_l51_495981ac44_108
                                                        value_141 = _Cell(value_140)
                                                        _stmt_stack[-1].append(value_141)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_142 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_142)
                                                                value_143 = _Cell(value_142)
                                                                _stmt_stack[-1].append(value_143)
                                                                value_144 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_143)
                                                                _stmt_stack[-1].append(value_144)
                                                                local_t2p_l54_0591951947_144 = value_144
                                                                _roots.scopes[-1].append(local_t2p_l54_0591951947_144)
                                                            with _roots.heap.statement_context:
                                                                value_146 = local_t2p_l54_0591951947_144
                                                                value_147 = _Cell(value_146)
                                                                _stmt_stack[-1].append(value_147)
                                                                value_148 = "parsedType"
                                                                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_148,))
                                                                _stmt_stack[-1].append(value_149)
                                                                value_150 = _Cell(value_149)
                                                                _stmt_stack[-1].append(value_150)
                                                                value_151 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_147, value_150)
                                                                _stmt_stack[-1].append(value_151)
                                                                local_t2p_l55_88de113ff7_151 = value_151
                                                                _roots.scopes[-1].append(local_t2p_l55_88de113ff7_151)
                                                            with _roots.heap.statement_context:
                                                                value_153 = local_t2p_l54_0591951947_144
                                                                value_154 = _Cell(value_153)
                                                                _stmt_stack[-1].append(value_154)
                                                                value_155 = local_t2p_l55_88de113ff7_151
                                                                value_156 = _Cell(value_155)
                                                                _stmt_stack[-1].append(value_156)
                                                                value_157 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_154, value_156)
                                                                _stmt_stack[-1].append(value_157)
                                                                local_t2p_l56_3eec12e389_157 = value_157
                                                                _roots.scopes[-1].append(local_t2p_l56_3eec12e389_157)
                                                            value_159 = local_t2p_l56_3eec12e389_157
                                                            value_160 = _Cell(value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = local_t2p_l54_0591951947_144
                                                            value_162 = _Cell(value_161)
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = local_t2p_l55_88de113ff7_151
                                                            value_164 = _Cell(value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_165 = local_t2p_l47_e24738c294_6.get()
                                                                    _stmt_stack[-1].append(value_165)
                                                                    value_166 = _Cell(value_165)
                                                                    _stmt_stack[-1].append(value_166)
                                                                    value_167 = _Cell("input")
                                                                    _stmt_stack[-1].append(value_167)
                                                                    value_168 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_166, value_167)
                                                                    _stmt_stack[-1].append(value_168)
                                                                    value_169 = _Cell(value_168)
                                                                    _stmt_stack[-1].append(value_169)
                                                                    value_170 = _roots.keep(_Vector([value_169], 1))
                                                                    local_t2p_l57_b6d032597d_170 = _roots.bind(_Cell(value_170))
                                                                value_172 = _roots.keep(local_t2p_l57_b6d032597d_170)
                                                                value_173 = value_172
                                                            value_174 = _Cell(value_173)
                                                            _stmt_stack[-1].append(value_174)
                                                            value_175 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_160, value_162, value_164, value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            value_176 = value_175
                                                        value_177 = _Cell(value_176)
                                                        _stmt_stack[-1].append(value_177)
                                                        value_178 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_141, value_177)
                                                    with _roots.heap.statement_context:
                                                        value_179 = local_t2p_l52_4223434bf1_112
                                                        value_180 = _Cell(value_179)
                                                        _stmt_stack[-1].append(value_180)
                                                        value_181 = local_t2p_l43_afdf41e8b9_2.get()
                                                        _stmt_stack[-1].append(value_181)
                                                        value_182 = _Cell(value_181)
                                                        _stmt_stack[-1].append(value_182)
                                                        value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182)
                                                        _stmt_stack[-1].append(value_183)
                                                        value_184 = _Cell(value_183)
                                                        _stmt_stack[-1].append(value_184)
                                                        value_185 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_185)
                                                        value_186 = _Cell(value_185)
                                                        _stmt_stack[-1].append(value_186)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_187 = local_t2p_l51_495981ac44_108
                                                                value_188 = _Cell(value_187)
                                                                _stmt_stack[-1].append(value_188)
                                                                value_189 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_188)
                                                                _stmt_stack[-1].append(value_189)
                                                                value_190 = _Cell(value_189)
                                                                _stmt_stack[-1].append(value_190)
                                                                value_191 = "indefinite"
                                                                value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                                                                _stmt_stack[-1].append(value_192)
                                                                value_193 = _Cell(value_192)
                                                                _stmt_stack[-1].append(value_193)
                                                                value_194 = _roots.keep(_Vector([value_190, value_193], 2))
                                                                local_t2p_l58_6c79e4146d_194 = _roots.bind(_Cell(value_194))
                                                            value_196 = _roots.keep(local_t2p_l58_6c79e4146d_194)
                                                            value_197 = value_196
                                                        value_198 = _Cell(value_197)
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = _Cell("translateOriginWithArticle")
                                                        _stmt_stack[-1].append(value_199)
                                                        value_200 = _Cell(True)
                                                        _stmt_stack[-1].append(value_200)
                                                        value_201 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_184, value_186, value_198, value_199, value_200)
                                                        _stmt_stack[-1].append(value_201)
                                                        value_202 = _Cell(value_201)
                                                        _stmt_stack[-1].append(value_202)
                                                        value_203 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_180, value_202)
                                                    with _roots.heap.statement_context:
                                                        value_204 = "Entrada inválida: esperava "
                                                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                                                        _stmt_stack[-1].append(value_205)
                                                        value_206 = _Cell(value_205)
                                                        _stmt_stack[-1].append(value_206)
                                                        value_207 = local_t2p_l50_a93244f920_104
                                                        value_208 = _Cell(value_207)
                                                        _stmt_stack[-1].append(value_208)
                                                        value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                                        _stmt_stack[-1].append(value_209)
                                                        value_210 = _Cell(value_209)
                                                        _stmt_stack[-1].append(value_210)
                                                        value_211 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_210)
                                                        _stmt_stack[-1].append(value_211)
                                                        value_212 = _Cell(value_211)
                                                        _stmt_stack[-1].append(value_212)
                                                        value_213 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_206, value_212)
                                                        _stmt_stack[-1].append(value_213)
                                                        value_214 = _Cell(value_213)
                                                        _stmt_stack[-1].append(value_214)
                                                        value_215 = ", recebeu "
                                                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                                        _stmt_stack[-1].append(value_216)
                                                        value_217 = _Cell(value_216)
                                                        _stmt_stack[-1].append(value_217)
                                                        value_218 = local_t2p_l52_4223434bf1_112
                                                        value_219 = _Cell(value_218)
                                                        _stmt_stack[-1].append(value_219)
                                                        value_220 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_219)
                                                        _stmt_stack[-1].append(value_220)
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_221)
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell(value_222)
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = ""
                                                        value_225 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_224,))
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = _Cell(value_225)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_223, value_226)
                                                        _stmt_stack[-1].append(value_227)
                                                        value_228 = _Cell(value_227)
                                                        _stmt_stack[-1].append(value_228)
                                                        value_229 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_217, value_228)
                                                        _stmt_stack[-1].append(value_229)
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_214, value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        raise _Return(value_231)
                                        value_101()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_232 = local_t2p_l49_dfa465f779_12
                                    value_233 = value_232 <= 1
                                    if value_233:
                                        def value_234():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                value_235 = local_t2p_l47_e24738c294_6.get()
                                                _stmt_stack[-1].append(value_235)
                                                value_236 = _Cell(value_235)
                                                _stmt_stack[-1].append(value_236)
                                                value_237 = _Cell("values")
                                                _stmt_stack[-1].append(value_237)
                                                value_238 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_236, value_237)
                                                _stmt_stack[-1].append(value_238)
                                                value_239 = _Cell(value_238)
                                                _stmt_stack[-1].append(value_239)
                                                value_240 = _Cell("length")
                                                _stmt_stack[-1].append(value_240)
                                                value_241 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_239, value_240)
                                                _stmt_stack[-1].append(value_241)
                                                value_242 = _Cell(value_241)
                                                _stmt_stack[-1].append(value_242)
                                                value_243 = 1.0
                                                value_244 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_243,))
                                                _stmt_stack[-1].append(value_244)
                                                value_245 = _Cell(value_244)
                                                _stmt_stack[-1].append(value_245)
                                                value_246 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_242, value_245)
                                                value_247 = value_246
                                                value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_247,))
                                                _stmt_stack[-1].append(value_248)
                                                value_249 = _Cell(value_248)
                                                _stmt_stack[-1].append(value_249)
                                                value_250 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_249)
                                                if value_250:
                                                    with _roots.heap.statement_context:
                                                        value_251 = "Entrada inválida: esperava "
                                                        value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                                                        _stmt_stack[-1].append(value_252)
                                                        value_253 = _Cell(value_252)
                                                        _stmt_stack[-1].append(value_253)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_254 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_254)
                                                                value_255 = _Cell(value_254)
                                                                _stmt_stack[-1].append(value_255)
                                                                value_256 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_255)
                                                                _stmt_stack[-1].append(value_256)
                                                                local_t2p_l59_1390630493_256 = value_256
                                                                _roots.scopes[-1].append(local_t2p_l59_1390630493_256)
                                                            with _roots.heap.statement_context:
                                                                value_258 = local_t2p_l59_1390630493_256
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = "stringifyPrimitive"
                                                                value_261 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_260,))
                                                                _stmt_stack[-1].append(value_261)
                                                                value_262 = _Cell(value_261)
                                                                _stmt_stack[-1].append(value_262)
                                                                value_263 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_259, value_262)
                                                                _stmt_stack[-1].append(value_263)
                                                                local_t2p_l60_9f8a8b22eb_263 = value_263
                                                                _roots.scopes[-1].append(local_t2p_l60_9f8a8b22eb_263)
                                                            with _roots.heap.statement_context:
                                                                value_265 = local_t2p_l59_1390630493_256
                                                                value_266 = _Cell(value_265)
                                                                _stmt_stack[-1].append(value_266)
                                                                value_267 = local_t2p_l60_9f8a8b22eb_263
                                                                value_268 = _Cell(value_267)
                                                                _stmt_stack[-1].append(value_268)
                                                                value_269 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_266, value_268)
                                                                _stmt_stack[-1].append(value_269)
                                                                local_t2p_l61_2f58a2b6a6_269 = value_269
                                                                _roots.scopes[-1].append(local_t2p_l61_2f58a2b6a6_269)
                                                            value_271 = local_t2p_l61_2f58a2b6a6_269
                                                            value_272 = _Cell(value_271)
                                                            _stmt_stack[-1].append(value_272)
                                                            value_273 = local_t2p_l59_1390630493_256
                                                            value_274 = _Cell(value_273)
                                                            _stmt_stack[-1].append(value_274)
                                                            value_275 = local_t2p_l60_9f8a8b22eb_263
                                                            value_276 = _Cell(value_275)
                                                            _stmt_stack[-1].append(value_276)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_277 = local_t2p_l47_e24738c294_6.get()
                                                                    _stmt_stack[-1].append(value_277)
                                                                    value_278 = _Cell(value_277)
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = _Cell("values")
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_278, value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell(value_280)
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = 0.0
                                                                    value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_282,))
                                                                    _stmt_stack[-1].append(value_283)
                                                                    value_284 = _Cell(value_283)
                                                                    _stmt_stack[-1].append(value_284)
                                                                    value_285 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_281, value_284)
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = _Cell(value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = _roots.keep(_Vector([value_286], 1))
                                                                    local_t2p_l62_b3013a9588_287 = _roots.bind(_Cell(value_287))
                                                                value_289 = _roots.keep(local_t2p_l62_b3013a9588_287)
                                                                value_290 = value_289
                                                            value_291 = _Cell(value_290)
                                                            _stmt_stack[-1].append(value_291)
                                                            value_292 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_272, value_274, value_276, value_291)
                                                            _stmt_stack[-1].append(value_292)
                                                            value_293 = value_292
                                                        value_294 = _Cell(value_293)
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = _Cell(value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        value_297 = ""
                                                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = _Cell(value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_296, value_299)
                                                        _stmt_stack[-1].append(value_300)
                                                        value_301 = _Cell(value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        value_302 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_253, value_301)
                                                        _stmt_stack[-1].append(value_302)
                                                        raise _Return(value_302)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_303 = "Opção inválida: esperava uma das seguintes opções: "
                                                value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                                                _stmt_stack[-1].append(value_304)
                                                value_305 = _Cell(value_304)
                                                _stmt_stack[-1].append(value_305)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_306 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                        _stmt_stack[-1].append(value_306)
                                                        value_307 = _Cell(value_306)
                                                        _stmt_stack[-1].append(value_307)
                                                        value_308 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_307)
                                                        _stmt_stack[-1].append(value_308)
                                                        local_t2p_l63_db453540ac_308 = value_308
                                                        _roots.scopes[-1].append(local_t2p_l63_db453540ac_308)
                                                    with _roots.heap.statement_context:
                                                        value_310 = local_t2p_l63_db453540ac_308
                                                        value_311 = _Cell(value_310)
                                                        _stmt_stack[-1].append(value_311)
                                                        value_312 = "joinValues"
                                                        value_313 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_312,))
                                                        _stmt_stack[-1].append(value_313)
                                                        value_314 = _Cell(value_313)
                                                        _stmt_stack[-1].append(value_314)
                                                        value_315 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_311, value_314)
                                                        _stmt_stack[-1].append(value_315)
                                                        local_t2p_l64_adcd6ff785_315 = value_315
                                                        _roots.scopes[-1].append(local_t2p_l64_adcd6ff785_315)
                                                    with _roots.heap.statement_context:
                                                        value_317 = local_t2p_l63_db453540ac_308
                                                        value_318 = _Cell(value_317)
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = local_t2p_l64_adcd6ff785_315
                                                        value_320 = _Cell(value_319)
                                                        _stmt_stack[-1].append(value_320)
                                                        value_321 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_318, value_320)
                                                        _stmt_stack[-1].append(value_321)
                                                        local_t2p_l65_f9c133897b_321 = value_321
                                                        _roots.scopes[-1].append(local_t2p_l65_f9c133897b_321)
                                                    value_323 = local_t2p_l65_f9c133897b_321
                                                    value_324 = _Cell(value_323)
                                                    _stmt_stack[-1].append(value_324)
                                                    value_325 = local_t2p_l63_db453540ac_308
                                                    value_326 = _Cell(value_325)
                                                    _stmt_stack[-1].append(value_326)
                                                    value_327 = local_t2p_l64_adcd6ff785_315
                                                    value_328 = _Cell(value_327)
                                                    _stmt_stack[-1].append(value_328)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_329 = local_t2p_l47_e24738c294_6.get()
                                                            _stmt_stack[-1].append(value_329)
                                                            value_330 = _Cell(value_329)
                                                            _stmt_stack[-1].append(value_330)
                                                            value_331 = _Cell("values")
                                                            _stmt_stack[-1].append(value_331)
                                                            value_332 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_330, value_331)
                                                            _stmt_stack[-1].append(value_332)
                                                            value_333 = _Cell(value_332)
                                                            _stmt_stack[-1].append(value_333)
                                                            value_334 = "|"
                                                            value_335 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_334,))
                                                            _stmt_stack[-1].append(value_335)
                                                            value_336 = _Cell(value_335)
                                                            _stmt_stack[-1].append(value_336)
                                                            value_337 = _roots.keep(_Vector([value_333, value_336], 2))
                                                            local_t2p_l66_5e235f308e_337 = _roots.bind(_Cell(value_337))
                                                        value_339 = _roots.keep(local_t2p_l66_5e235f308e_337)
                                                        value_340 = value_339
                                                    value_341 = _Cell(value_340)
                                                    _stmt_stack[-1].append(value_341)
                                                    value_342 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_324, value_326, value_328, value_341)
                                                    _stmt_stack[-1].append(value_342)
                                                    value_343 = value_342
                                                value_344 = _Cell(value_343)
                                                _stmt_stack[-1].append(value_344)
                                                value_345 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_344)
                                                _stmt_stack[-1].append(value_345)
                                                value_346 = _Cell(value_345)
                                                _stmt_stack[-1].append(value_346)
                                                value_347 = ""
                                                value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                                                _stmt_stack[-1].append(value_348)
                                                value_349 = _Cell(value_348)
                                                _stmt_stack[-1].append(value_349)
                                                value_350 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_346, value_349)
                                                _stmt_stack[-1].append(value_350)
                                                value_351 = _Cell(value_350)
                                                _stmt_stack[-1].append(value_351)
                                                value_352 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_305, value_351)
                                                _stmt_stack[-1].append(value_352)
                                                raise _Return(value_352)
                                        value_234()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_353 = local_t2p_l49_dfa465f779_12
                                    value_354 = value_353 <= 2
                                    if value_354:
                                        def value_355():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_356 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_356)
                                                        value_357 = _Cell(False)
                                                        _stmt_stack[-1].append(value_357)
                                                        value_358 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_356, value_357)
                                                        _stmt_stack[-1].append(value_358)
                                                        local_t2p_l67_c324e1f797_358 = value_358
                                                        _roots.scopes[-1].append(local_t2p_l67_c324e1f797_358)
                                                    with _roots.heap.statement_context:
                                                        value_360 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_360)
                                                        value_361 = _Cell(False)
                                                        _stmt_stack[-1].append(value_361)
                                                        value_362 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_360, value_361)
                                                        _stmt_stack[-1].append(value_362)
                                                        local_t2p_l68_7c1e8a52bd_362 = value_362
                                                        _roots.scopes[-1].append(local_t2p_l68_7c1e8a52bd_362)
                                                    with _roots.heap.statement_context:
                                                        value_364 = local_t2p_l67_c324e1f797_358
                                                        value_365 = _Cell(value_364)
                                                        _stmt_stack[-1].append(value_365)
                                                        value_366 = local_t2p_l47_e24738c294_6.get()
                                                        _stmt_stack[-1].append(value_366)
                                                        value_367 = _Cell(value_366)
                                                        _stmt_stack[-1].append(value_367)
                                                        value_368 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_368)
                                                        value_369 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_367, value_368)
                                                        _stmt_stack[-1].append(value_369)
                                                        value_370 = _Cell(value_369)
                                                        _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_370)
                                                        if value_371:
                                                            value_373 = "<="
                                                            value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_373,))
                                                            _stmt_stack[-1].append(value_374)
                                                            value_372 = value_374
                                                        else:
                                                            value_375 = "<"
                                                            value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                                                            _stmt_stack[-1].append(value_376)
                                                            value_372 = value_376
                                                        value_377 = _Cell(value_372)
                                                        _stmt_stack[-1].append(value_377)
                                                        value_378 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_365, value_377)
                                                    with _roots.heap.statement_context:
                                                        value_379 = local_t2p_l68_7c1e8a52bd_362
                                                        value_380 = _Cell(value_379)
                                                        _stmt_stack[-1].append(value_380)
                                                        value_381 = local_t2p_l41_2e65edf862_0.get()
                                                        _stmt_stack[-1].append(value_381)
                                                        value_382 = _Cell(value_381)
                                                        _stmt_stack[-1].append(value_382)
                                                        value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382)
                                                        _stmt_stack[-1].append(value_383)
                                                        value_384 = _Cell(value_383)
                                                        _stmt_stack[-1].append(value_384)
                                                        value_385 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_385)
                                                        value_386 = _Cell(value_385)
                                                        _stmt_stack[-1].append(value_386)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_387 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_387)
                                                                value_388 = _Cell(value_387)
                                                                _stmt_stack[-1].append(value_388)
                                                                value_389 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_389)
                                                                value_390 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_388, value_389)
                                                                _stmt_stack[-1].append(value_390)
                                                                value_391 = _Cell(value_390)
                                                                _stmt_stack[-1].append(value_391)
                                                                value_392 = _roots.keep(_Vector([value_391], 1))
                                                                local_t2p_l69_b7c6e616fa_392 = _roots.bind(_Cell(value_392))
                                                            value_394 = _roots.keep(local_t2p_l69_b7c6e616fa_392)
                                                            value_395 = value_394
                                                        value_396 = _Cell(value_395)
                                                        _stmt_stack[-1].append(value_396)
                                                        value_397 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_397)
                                                        value_398 = _Cell(True)
                                                        _stmt_stack[-1].append(value_398)
                                                        value_399 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_384, value_386, value_396, value_397, value_398)
                                                        _stmt_stack[-1].append(value_399)
                                                        value_400 = _Cell(value_399)
                                                        _stmt_stack[-1].append(value_400)
                                                        value_401 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_380, value_400)
                                                    with _roots.heap.statement_context:
                                                        value_402 = local_t2p_l68_7c1e8a52bd_362
                                                        value_403 = _Cell(value_402)
                                                        _stmt_stack[-1].append(value_403)
                                                        value_404 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_403)
                                                        _stmt_stack[-1].append(value_404)
                                                        value_405 = _Cell(value_404)
                                                        _stmt_stack[-1].append(value_405)
                                                        value_406 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_405)
                                                        if value_406:
                                                            with _roots.heap.statement_context:
                                                                value_407 = "Demasiado grande: esperava que "
                                                                value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                                                                _stmt_stack[-1].append(value_408)
                                                                value_409 = _Cell(value_408)
                                                                _stmt_stack[-1].append(value_409)
                                                                value_410 = local_t2p_l43_afdf41e8b9_2.get()
                                                                _stmt_stack[-1].append(value_410)
                                                                value_411 = _Cell(value_410)
                                                                _stmt_stack[-1].append(value_411)
                                                                value_412 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_411)
                                                                _stmt_stack[-1].append(value_412)
                                                                value_413 = _Cell(value_412)
                                                                _stmt_stack[-1].append(value_413)
                                                                value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_414)
                                                                value_415 = _Cell(value_414)
                                                                _stmt_stack[-1].append(value_415)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_416 = local_t2p_l47_e24738c294_6.get()
                                                                        _stmt_stack[-1].append(value_416)
                                                                        value_417 = _Cell(value_416)
                                                                        _stmt_stack[-1].append(value_417)
                                                                        value_418 = _Cell("origin")
                                                                        _stmt_stack[-1].append(value_418)
                                                                        value_419 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_417, value_418)
                                                                        _stmt_stack[-1].append(value_419)
                                                                        value_420 = _Cell(value_419)
                                                                        _stmt_stack[-1].append(value_420)
                                                                        value_421 = "definite"
                                                                        value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_421,))
                                                                        _stmt_stack[-1].append(value_422)
                                                                        value_423 = _Cell(value_422)
                                                                        _stmt_stack[-1].append(value_423)
                                                                        value_424 = _roots.keep(_Vector([value_420, value_423], 2))
                                                                        local_t2p_l70_df915044d4_424 = _roots.bind(_Cell(value_424))
                                                                    value_426 = _roots.keep(local_t2p_l70_df915044d4_424)
                                                                    value_427 = value_426
                                                                value_428 = _Cell(value_427)
                                                                _stmt_stack[-1].append(value_428)
                                                                value_429 = _Cell("translateOriginWithArticle")
                                                                _stmt_stack[-1].append(value_429)
                                                                value_430 = _Cell(True)
                                                                _stmt_stack[-1].append(value_430)
                                                                value_431 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_413, value_415, value_428, value_429, value_430)
                                                                _stmt_stack[-1].append(value_431)
                                                                value_432 = _Cell(value_431)
                                                                _stmt_stack[-1].append(value_432)
                                                                value_433 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_432)
                                                                _stmt_stack[-1].append(value_433)
                                                                value_434 = _Cell(value_433)
                                                                _stmt_stack[-1].append(value_434)
                                                                value_435 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_409, value_434)
                                                                _stmt_stack[-1].append(value_435)
                                                                value_436 = _Cell(value_435)
                                                                _stmt_stack[-1].append(value_436)
                                                                value_437 = " tivesse "
                                                                value_438 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_437,))
                                                                _stmt_stack[-1].append(value_438)
                                                                value_439 = _Cell(value_438)
                                                                _stmt_stack[-1].append(value_439)
                                                                value_440 = local_t2p_l67_c324e1f797_358
                                                                value_441 = _Cell(value_440)
                                                                _stmt_stack[-1].append(value_441)
                                                                value_442 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_441)
                                                                _stmt_stack[-1].append(value_442)
                                                                value_443 = _Cell(value_442)
                                                                _stmt_stack[-1].append(value_443)
                                                                value_444 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_443)
                                                                _stmt_stack[-1].append(value_444)
                                                                value_445 = _Cell(value_444)
                                                                _stmt_stack[-1].append(value_445)
                                                                value_446 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_439, value_445)
                                                                _stmt_stack[-1].append(value_446)
                                                                value_447 = _Cell(value_446)
                                                                _stmt_stack[-1].append(value_447)
                                                                value_448 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_436, value_447)
                                                                _stmt_stack[-1].append(value_448)
                                                                value_449 = _Cell(value_448)
                                                                _stmt_stack[-1].append(value_449)
                                                                value_450 = " "
                                                                value_451 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_450,))
                                                                _stmt_stack[-1].append(value_451)
                                                                value_452 = _Cell(value_451)
                                                                _stmt_stack[-1].append(value_452)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_453 = local_t2p_l47_e24738c294_6.get()
                                                                        _stmt_stack[-1].append(value_453)
                                                                        value_454 = _Cell(value_453)
                                                                        _stmt_stack[-1].append(value_454)
                                                                        value_455 = _Cell("maximum")
                                                                        _stmt_stack[-1].append(value_455)
                                                                        value_456 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_454, value_455)
                                                                        _stmt_stack[-1].append(value_456)
                                                                        local_t2p_l71_410ee583b3_456 = value_456
                                                                        _roots.scopes[-1].append(local_t2p_l71_410ee583b3_456)
                                                                    with _roots.heap.statement_context:
                                                                        value_458 = local_t2p_l71_410ee583b3_456
                                                                        value_459 = _Cell(value_458)
                                                                        _stmt_stack[-1].append(value_459)
                                                                        value_460 = "toString"
                                                                        value_461 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_460,))
                                                                        _stmt_stack[-1].append(value_461)
                                                                        value_462 = _Cell(value_461)
                                                                        _stmt_stack[-1].append(value_462)
                                                                        value_463 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_459, value_462)
                                                                        _stmt_stack[-1].append(value_463)
                                                                        local_t2p_l72_8a8b358134_463 = value_463
                                                                        _roots.scopes[-1].append(local_t2p_l72_8a8b358134_463)
                                                                    with _roots.heap.statement_context:
                                                                        value_465 = local_t2p_l71_410ee583b3_456
                                                                        value_466 = _Cell(value_465)
                                                                        _stmt_stack[-1].append(value_466)
                                                                        value_467 = local_t2p_l72_8a8b358134_463
                                                                        value_468 = _Cell(value_467)
                                                                        _stmt_stack[-1].append(value_468)
                                                                        value_469 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_466, value_468)
                                                                        _stmt_stack[-1].append(value_469)
                                                                        local_t2p_l73_0c46b7f83c_469 = value_469
                                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_469)
                                                                    value_471 = local_t2p_l73_0c46b7f83c_469
                                                                    value_472 = _Cell(value_471)
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = local_t2p_l71_410ee583b3_456
                                                                    value_474 = _Cell(value_473)
                                                                    _stmt_stack[-1].append(value_474)
                                                                    value_475 = local_t2p_l72_8a8b358134_463
                                                                    value_476 = _Cell(value_475)
                                                                    _stmt_stack[-1].append(value_476)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_477 = _Vector([], 0)
                                                                            local_t2p_l74_dfd2936577_477 = _roots.bind(_Cell(value_477))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_479 = _roots.keep(local_t2p_l74_dfd2936577_477)
                                                                        value_480 = value_479
                                                                    value_481 = _Cell(value_480)
                                                                    _stmt_stack[-1].append(value_481)
                                                                    value_482 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_472, value_474, value_476, value_481)
                                                                    _stmt_stack[-1].append(value_482)
                                                                    value_483 = value_482
                                                                value_484 = _Cell(value_483)
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = _Cell(value_485)
                                                                _stmt_stack[-1].append(value_486)
                                                                value_487 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_452, value_486)
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = _Cell(value_487)
                                                                _stmt_stack[-1].append(value_488)
                                                                value_489 = " "
                                                                value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                                                                _stmt_stack[-1].append(value_490)
                                                                value_491 = _Cell(value_490)
                                                                _stmt_stack[-1].append(value_491)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_492 = local_t2p_l68_7c1e8a52bd_362
                                                                        value_493 = _Cell(value_492)
                                                                        _stmt_stack[-1].append(value_493)
                                                                        value_494 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_493)
                                                                        _stmt_stack[-1].append(value_494)
                                                                        value_495 = _Cell(value_494)
                                                                        _stmt_stack[-1].append(value_495)
                                                                        value_496 = _Cell("unit")
                                                                        _stmt_stack[-1].append(value_496)
                                                                        value_497 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_495, value_496)
                                                                        _stmt_stack[-1].append(value_497)
                                                                        local_t2p_l75_8904cfc5f1_497 = value_497
                                                                        _roots.scopes[-1].append(local_t2p_l75_8904cfc5f1_497)
                                                                    value_499 = local_t2p_l75_8904cfc5f1_497
                                                                    value_500 = value_499.tag
                                                                    value_501 = value_500 == 0
                                                                    value_502 = value_501
                                                                    if not value_501:
                                                                        value_503 = local_t2p_l75_8904cfc5f1_497
                                                                        value_504 = value_503.tag
                                                                        value_505 = value_504 == 1
                                                                        value_502 = value_505
                                                                    if value_502:
                                                                        value_507 = "elementos"
                                                                        value_508 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_507,))
                                                                        _stmt_stack[-1].append(value_508)
                                                                        value_506 = value_508
                                                                    else:
                                                                        value_509 = local_t2p_l75_8904cfc5f1_497
                                                                        value_506 = value_509
                                                                    value_510 = _roots.keep(value_506)
                                                                value_511 = _Cell(value_510)
                                                                _stmt_stack[-1].append(value_511)
                                                                value_512 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_511)
                                                                _stmt_stack[-1].append(value_512)
                                                                value_513 = _Cell(value_512)
                                                                _stmt_stack[-1].append(value_513)
                                                                value_514 = ""
                                                                value_515 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_514,))
                                                                _stmt_stack[-1].append(value_515)
                                                                value_516 = _Cell(value_515)
                                                                _stmt_stack[-1].append(value_516)
                                                                value_517 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_513, value_516)
                                                                _stmt_stack[-1].append(value_517)
                                                                value_518 = _Cell(value_517)
                                                                _stmt_stack[-1].append(value_518)
                                                                value_519 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_491, value_518)
                                                                _stmt_stack[-1].append(value_519)
                                                                value_520 = _Cell(value_519)
                                                                _stmt_stack[-1].append(value_520)
                                                                value_521 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_488, value_520)
                                                                _stmt_stack[-1].append(value_521)
                                                                value_522 = _Cell(value_521)
                                                                _stmt_stack[-1].append(value_522)
                                                                value_523 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_449, value_522)
                                                                _stmt_stack[-1].append(value_523)
                                                                raise _Return(value_523)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_524 = "Demasiado grande: esperava que "
                                                        value_525 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_524,))
                                                        _stmt_stack[-1].append(value_525)
                                                        value_526 = _Cell(value_525)
                                                        _stmt_stack[-1].append(value_526)
                                                        value_527 = local_t2p_l43_afdf41e8b9_2.get()
                                                        _stmt_stack[-1].append(value_527)
                                                        value_528 = _Cell(value_527)
                                                        _stmt_stack[-1].append(value_528)
                                                        value_529 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_528)
                                                        _stmt_stack[-1].append(value_529)
                                                        value_530 = _Cell(value_529)
                                                        _stmt_stack[-1].append(value_530)
                                                        value_531 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_531)
                                                        value_532 = _Cell(value_531)
                                                        _stmt_stack[-1].append(value_532)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_533 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_533)
                                                                value_534 = _Cell(value_533)
                                                                _stmt_stack[-1].append(value_534)
                                                                value_535 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_534, value_535)
                                                                _stmt_stack[-1].append(value_536)
                                                                value_537 = _Cell(value_536)
                                                                _stmt_stack[-1].append(value_537)
                                                                value_538 = "definite"
                                                                value_539 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_538,))
                                                                _stmt_stack[-1].append(value_539)
                                                                value_540 = _Cell(value_539)
                                                                _stmt_stack[-1].append(value_540)
                                                                value_541 = _roots.keep(_Vector([value_537, value_540], 2))
                                                                local_t2p_l76_7abea40ec6_541 = _roots.bind(_Cell(value_541))
                                                            value_543 = _roots.keep(local_t2p_l76_7abea40ec6_541)
                                                            value_544 = value_543
                                                        value_545 = _Cell(value_544)
                                                        _stmt_stack[-1].append(value_545)
                                                        value_546 = _Cell("translateOriginWithArticle")
                                                        _stmt_stack[-1].append(value_546)
                                                        value_547 = _Cell(True)
                                                        _stmt_stack[-1].append(value_547)
                                                        value_548 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_530, value_532, value_545, value_546, value_547)
                                                        _stmt_stack[-1].append(value_548)
                                                        value_549 = _Cell(value_548)
                                                        _stmt_stack[-1].append(value_549)
                                                        value_550 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_549)
                                                        _stmt_stack[-1].append(value_550)
                                                        value_551 = _Cell(value_550)
                                                        _stmt_stack[-1].append(value_551)
                                                        value_552 = " fosse "
                                                        value_553 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_552,))
                                                        _stmt_stack[-1].append(value_553)
                                                        value_554 = _Cell(value_553)
                                                        _stmt_stack[-1].append(value_554)
                                                        value_555 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_551, value_554)
                                                        _stmt_stack[-1].append(value_555)
                                                        value_556 = _Cell(value_555)
                                                        _stmt_stack[-1].append(value_556)
                                                        value_557 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_526, value_556)
                                                        _stmt_stack[-1].append(value_557)
                                                        value_558 = _Cell(value_557)
                                                        _stmt_stack[-1].append(value_558)
                                                        value_559 = local_t2p_l67_c324e1f797_358
                                                        value_560 = _Cell(value_559)
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_560)
                                                        _stmt_stack[-1].append(value_561)
                                                        value_562 = _Cell(value_561)
                                                        _stmt_stack[-1].append(value_562)
                                                        value_563 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_562)
                                                        _stmt_stack[-1].append(value_563)
                                                        value_564 = _Cell(value_563)
                                                        _stmt_stack[-1].append(value_564)
                                                        value_565 = " "
                                                        value_566 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_565,))
                                                        _stmt_stack[-1].append(value_566)
                                                        value_567 = _Cell(value_566)
                                                        _stmt_stack[-1].append(value_567)
                                                        value_568 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_564, value_567)
                                                        _stmt_stack[-1].append(value_568)
                                                        value_569 = _Cell(value_568)
                                                        _stmt_stack[-1].append(value_569)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_570 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_570)
                                                                value_571 = _Cell(value_570)
                                                                _stmt_stack[-1].append(value_571)
                                                                value_572 = _Cell("maximum")
                                                                _stmt_stack[-1].append(value_572)
                                                                value_573 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_571, value_572)
                                                                _stmt_stack[-1].append(value_573)
                                                                local_t2p_l77_93acd82ba8_573 = value_573
                                                                _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_573)
                                                            with _roots.heap.statement_context:
                                                                value_575 = local_t2p_l77_93acd82ba8_573
                                                                value_576 = _Cell(value_575)
                                                                _stmt_stack[-1].append(value_576)
                                                                value_577 = "toString"
                                                                value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_577,))
                                                                _stmt_stack[-1].append(value_578)
                                                                value_579 = _Cell(value_578)
                                                                _stmt_stack[-1].append(value_579)
                                                                value_580 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_576, value_579)
                                                                _stmt_stack[-1].append(value_580)
                                                                local_t2p_l78_74f2c69a00_580 = value_580
                                                                _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_580)
                                                            with _roots.heap.statement_context:
                                                                value_582 = local_t2p_l77_93acd82ba8_573
                                                                value_583 = _Cell(value_582)
                                                                _stmt_stack[-1].append(value_583)
                                                                value_584 = local_t2p_l78_74f2c69a00_580
                                                                value_585 = _Cell(value_584)
                                                                _stmt_stack[-1].append(value_585)
                                                                value_586 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_583, value_585)
                                                                _stmt_stack[-1].append(value_586)
                                                                local_t2p_l79_e582939d8a_586 = value_586
                                                                _roots.scopes[-1].append(local_t2p_l79_e582939d8a_586)
                                                            value_588 = local_t2p_l79_e582939d8a_586
                                                            value_589 = _Cell(value_588)
                                                            _stmt_stack[-1].append(value_589)
                                                            value_590 = local_t2p_l77_93acd82ba8_573
                                                            value_591 = _Cell(value_590)
                                                            _stmt_stack[-1].append(value_591)
                                                            value_592 = local_t2p_l78_74f2c69a00_580
                                                            value_593 = _Cell(value_592)
                                                            _stmt_stack[-1].append(value_593)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_594 = _Vector([], 0)
                                                                    local_t2p_l80_57d75c6e32_594 = _roots.bind(_Cell(value_594))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_596 = _roots.keep(local_t2p_l80_57d75c6e32_594)
                                                                value_597 = value_596
                                                            value_598 = _Cell(value_597)
                                                            _stmt_stack[-1].append(value_598)
                                                            value_599 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_589, value_591, value_593, value_598)
                                                            _stmt_stack[-1].append(value_599)
                                                            value_600 = value_599
                                                        value_601 = _Cell(value_600)
                                                        _stmt_stack[-1].append(value_601)
                                                        value_602 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_601)
                                                        _stmt_stack[-1].append(value_602)
                                                        value_603 = _Cell(value_602)
                                                        _stmt_stack[-1].append(value_603)
                                                        value_604 = ""
                                                        value_605 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_604,))
                                                        _stmt_stack[-1].append(value_605)
                                                        value_606 = _Cell(value_605)
                                                        _stmt_stack[-1].append(value_606)
                                                        value_607 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_603, value_606)
                                                        _stmt_stack[-1].append(value_607)
                                                        value_608 = _Cell(value_607)
                                                        _stmt_stack[-1].append(value_608)
                                                        value_609 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_569, value_608)
                                                        _stmt_stack[-1].append(value_609)
                                                        value_610 = _Cell(value_609)
                                                        _stmt_stack[-1].append(value_610)
                                                        value_611 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_558, value_610)
                                                        _stmt_stack[-1].append(value_611)
                                                        raise _Return(value_611)
                                        value_355()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_612 = local_t2p_l49_dfa465f779_12
                                    value_613 = value_612 <= 3
                                    if value_613:
                                        def value_614():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_615 = _Cell("adj")
                                                        _stmt_stack[-1].append(value_615)
                                                        value_616 = _Cell(False)
                                                        _stmt_stack[-1].append(value_616)
                                                        value_617 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_615, value_616)
                                                        _stmt_stack[-1].append(value_617)
                                                        local_t2p_l81_ac80d6242e_617 = value_617
                                                        _roots.scopes[-1].append(local_t2p_l81_ac80d6242e_617)
                                                    with _roots.heap.statement_context:
                                                        value_619 = _Cell("sizing")
                                                        _stmt_stack[-1].append(value_619)
                                                        value_620 = _Cell(False)
                                                        _stmt_stack[-1].append(value_620)
                                                        value_621 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_619, value_620)
                                                        _stmt_stack[-1].append(value_621)
                                                        local_t2p_l82_620cd159b2_621 = value_621
                                                        _roots.scopes[-1].append(local_t2p_l82_620cd159b2_621)
                                                    with _roots.heap.statement_context:
                                                        value_623 = local_t2p_l81_ac80d6242e_617
                                                        value_624 = _Cell(value_623)
                                                        _stmt_stack[-1].append(value_624)
                                                        value_625 = local_t2p_l47_e24738c294_6.get()
                                                        _stmt_stack[-1].append(value_625)
                                                        value_626 = _Cell(value_625)
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = _Cell("inclusive")
                                                        _stmt_stack[-1].append(value_627)
                                                        value_628 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_626, value_627)
                                                        _stmt_stack[-1].append(value_628)
                                                        value_629 = _Cell(value_628)
                                                        _stmt_stack[-1].append(value_629)
                                                        value_630 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_629)
                                                        if value_630:
                                                            value_632 = ">="
                                                            value_633 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_632,))
                                                            _stmt_stack[-1].append(value_633)
                                                            value_631 = value_633
                                                        else:
                                                            value_634 = ">"
                                                            value_635 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_634,))
                                                            _stmt_stack[-1].append(value_635)
                                                            value_631 = value_635
                                                        value_636 = _Cell(value_631)
                                                        _stmt_stack[-1].append(value_636)
                                                        value_637 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_624, value_636)
                                                    with _roots.heap.statement_context:
                                                        value_638 = local_t2p_l82_620cd159b2_621
                                                        value_639 = _Cell(value_638)
                                                        _stmt_stack[-1].append(value_639)
                                                        value_640 = local_t2p_l41_2e65edf862_0.get()
                                                        _stmt_stack[-1].append(value_640)
                                                        value_641 = _Cell(value_640)
                                                        _stmt_stack[-1].append(value_641)
                                                        value_642 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_641)
                                                        _stmt_stack[-1].append(value_642)
                                                        value_643 = _Cell(value_642)
                                                        _stmt_stack[-1].append(value_643)
                                                        value_644 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_644)
                                                        value_645 = _Cell(value_644)
                                                        _stmt_stack[-1].append(value_645)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_646 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_646)
                                                                value_647 = _Cell(value_646)
                                                                _stmt_stack[-1].append(value_647)
                                                                value_648 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_648)
                                                                value_649 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_647, value_648)
                                                                _stmt_stack[-1].append(value_649)
                                                                value_650 = _Cell(value_649)
                                                                _stmt_stack[-1].append(value_650)
                                                                value_651 = _roots.keep(_Vector([value_650], 1))
                                                                local_t2p_l83_8862fa430a_651 = _roots.bind(_Cell(value_651))
                                                            value_653 = _roots.keep(local_t2p_l83_8862fa430a_651)
                                                            value_654 = value_653
                                                        value_655 = _Cell(value_654)
                                                        _stmt_stack[-1].append(value_655)
                                                        value_656 = _Cell("getSizing")
                                                        _stmt_stack[-1].append(value_656)
                                                        value_657 = _Cell(True)
                                                        _stmt_stack[-1].append(value_657)
                                                        value_658 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_643, value_645, value_655, value_656, value_657)
                                                        _stmt_stack[-1].append(value_658)
                                                        value_659 = _Cell(value_658)
                                                        _stmt_stack[-1].append(value_659)
                                                        value_660 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_639, value_659)
                                                    with _roots.heap.statement_context:
                                                        value_661 = local_t2p_l82_620cd159b2_621
                                                        value_662 = _Cell(value_661)
                                                        _stmt_stack[-1].append(value_662)
                                                        value_663 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_662)
                                                        _stmt_stack[-1].append(value_663)
                                                        value_664 = _Cell(value_663)
                                                        _stmt_stack[-1].append(value_664)
                                                        value_665 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_664)
                                                        if value_665:
                                                            with _roots.heap.statement_context:
                                                                value_666 = "Demasiado pequeno: esperava que "
                                                                value_667 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_666,))
                                                                _stmt_stack[-1].append(value_667)
                                                                value_668 = _Cell(value_667)
                                                                _stmt_stack[-1].append(value_668)
                                                                value_669 = local_t2p_l43_afdf41e8b9_2.get()
                                                                _stmt_stack[-1].append(value_669)
                                                                value_670 = _Cell(value_669)
                                                                _stmt_stack[-1].append(value_670)
                                                                value_671 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_670)
                                                                _stmt_stack[-1].append(value_671)
                                                                value_672 = _Cell(value_671)
                                                                _stmt_stack[-1].append(value_672)
                                                                value_673 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_673)
                                                                value_674 = _Cell(value_673)
                                                                _stmt_stack[-1].append(value_674)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_675 = local_t2p_l47_e24738c294_6.get()
                                                                        _stmt_stack[-1].append(value_675)
                                                                        value_676 = _Cell(value_675)
                                                                        _stmt_stack[-1].append(value_676)
                                                                        value_677 = _Cell("origin")
                                                                        _stmt_stack[-1].append(value_677)
                                                                        value_678 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_676, value_677)
                                                                        _stmt_stack[-1].append(value_678)
                                                                        value_679 = _Cell(value_678)
                                                                        _stmt_stack[-1].append(value_679)
                                                                        value_680 = "definite"
                                                                        value_681 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_680,))
                                                                        _stmt_stack[-1].append(value_681)
                                                                        value_682 = _Cell(value_681)
                                                                        _stmt_stack[-1].append(value_682)
                                                                        value_683 = _roots.keep(_Vector([value_679, value_682], 2))
                                                                        local_t2p_l84_b80febd6a6_683 = _roots.bind(_Cell(value_683))
                                                                    value_685 = _roots.keep(local_t2p_l84_b80febd6a6_683)
                                                                    value_686 = value_685
                                                                value_687 = _Cell(value_686)
                                                                _stmt_stack[-1].append(value_687)
                                                                value_688 = _Cell("translateOriginWithArticle")
                                                                _stmt_stack[-1].append(value_688)
                                                                value_689 = _Cell(True)
                                                                _stmt_stack[-1].append(value_689)
                                                                value_690 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_672, value_674, value_687, value_688, value_689)
                                                                _stmt_stack[-1].append(value_690)
                                                                value_691 = _Cell(value_690)
                                                                _stmt_stack[-1].append(value_691)
                                                                value_692 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_691)
                                                                _stmt_stack[-1].append(value_692)
                                                                value_693 = _Cell(value_692)
                                                                _stmt_stack[-1].append(value_693)
                                                                value_694 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_668, value_693)
                                                                _stmt_stack[-1].append(value_694)
                                                                value_695 = _Cell(value_694)
                                                                _stmt_stack[-1].append(value_695)
                                                                value_696 = " tivesse "
                                                                value_697 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_696,))
                                                                _stmt_stack[-1].append(value_697)
                                                                value_698 = _Cell(value_697)
                                                                _stmt_stack[-1].append(value_698)
                                                                value_699 = local_t2p_l81_ac80d6242e_617
                                                                value_700 = _Cell(value_699)
                                                                _stmt_stack[-1].append(value_700)
                                                                value_701 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_700)
                                                                _stmt_stack[-1].append(value_701)
                                                                value_702 = _Cell(value_701)
                                                                _stmt_stack[-1].append(value_702)
                                                                value_703 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_702)
                                                                _stmt_stack[-1].append(value_703)
                                                                value_704 = _Cell(value_703)
                                                                _stmt_stack[-1].append(value_704)
                                                                value_705 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_698, value_704)
                                                                _stmt_stack[-1].append(value_705)
                                                                value_706 = _Cell(value_705)
                                                                _stmt_stack[-1].append(value_706)
                                                                value_707 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_695, value_706)
                                                                _stmt_stack[-1].append(value_707)
                                                                value_708 = _Cell(value_707)
                                                                _stmt_stack[-1].append(value_708)
                                                                value_709 = " "
                                                                value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_709,))
                                                                _stmt_stack[-1].append(value_710)
                                                                value_711 = _Cell(value_710)
                                                                _stmt_stack[-1].append(value_711)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_712 = local_t2p_l47_e24738c294_6.get()
                                                                        _stmt_stack[-1].append(value_712)
                                                                        value_713 = _Cell(value_712)
                                                                        _stmt_stack[-1].append(value_713)
                                                                        value_714 = _Cell("minimum")
                                                                        _stmt_stack[-1].append(value_714)
                                                                        value_715 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_713, value_714)
                                                                        _stmt_stack[-1].append(value_715)
                                                                        local_t2p_l85_d19e62c43f_715 = value_715
                                                                        _roots.scopes[-1].append(local_t2p_l85_d19e62c43f_715)
                                                                    with _roots.heap.statement_context:
                                                                        value_717 = local_t2p_l85_d19e62c43f_715
                                                                        value_718 = _Cell(value_717)
                                                                        _stmt_stack[-1].append(value_718)
                                                                        value_719 = "toString"
                                                                        value_720 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_719,))
                                                                        _stmt_stack[-1].append(value_720)
                                                                        value_721 = _Cell(value_720)
                                                                        _stmt_stack[-1].append(value_721)
                                                                        value_722 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_718, value_721)
                                                                        _stmt_stack[-1].append(value_722)
                                                                        local_t2p_l86_e42fdd540d_722 = value_722
                                                                        _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_722)
                                                                    with _roots.heap.statement_context:
                                                                        value_724 = local_t2p_l85_d19e62c43f_715
                                                                        value_725 = _Cell(value_724)
                                                                        _stmt_stack[-1].append(value_725)
                                                                        value_726 = local_t2p_l86_e42fdd540d_722
                                                                        value_727 = _Cell(value_726)
                                                                        _stmt_stack[-1].append(value_727)
                                                                        value_728 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_725, value_727)
                                                                        _stmt_stack[-1].append(value_728)
                                                                        local_t2p_l87_b8501ed3b0_728 = value_728
                                                                        _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_728)
                                                                    value_730 = local_t2p_l87_b8501ed3b0_728
                                                                    value_731 = _Cell(value_730)
                                                                    _stmt_stack[-1].append(value_731)
                                                                    value_732 = local_t2p_l85_d19e62c43f_715
                                                                    value_733 = _Cell(value_732)
                                                                    _stmt_stack[-1].append(value_733)
                                                                    value_734 = local_t2p_l86_e42fdd540d_722
                                                                    value_735 = _Cell(value_734)
                                                                    _stmt_stack[-1].append(value_735)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_736 = _Vector([], 0)
                                                                            local_t2p_l88_53a4f681e3_736 = _roots.bind(_Cell(value_736))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_738 = _roots.keep(local_t2p_l88_53a4f681e3_736)
                                                                        value_739 = value_738
                                                                    value_740 = _Cell(value_739)
                                                                    _stmt_stack[-1].append(value_740)
                                                                    value_741 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_731, value_733, value_735, value_740)
                                                                    _stmt_stack[-1].append(value_741)
                                                                    value_742 = value_741
                                                                value_743 = _Cell(value_742)
                                                                _stmt_stack[-1].append(value_743)
                                                                value_744 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_743)
                                                                _stmt_stack[-1].append(value_744)
                                                                value_745 = _Cell(value_744)
                                                                _stmt_stack[-1].append(value_745)
                                                                value_746 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_711, value_745)
                                                                _stmt_stack[-1].append(value_746)
                                                                value_747 = _Cell(value_746)
                                                                _stmt_stack[-1].append(value_747)
                                                                value_748 = " "
                                                                value_749 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_748,))
                                                                _stmt_stack[-1].append(value_749)
                                                                value_750 = _Cell(value_749)
                                                                _stmt_stack[-1].append(value_750)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_751 = local_t2p_l82_620cd159b2_621
                                                                        value_752 = _Cell(value_751)
                                                                        _stmt_stack[-1].append(value_752)
                                                                        value_753 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_752)
                                                                        _stmt_stack[-1].append(value_753)
                                                                        value_754 = _Cell(value_753)
                                                                        _stmt_stack[-1].append(value_754)
                                                                        value_755 = _Cell("unit")
                                                                        _stmt_stack[-1].append(value_755)
                                                                        value_756 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_754, value_755)
                                                                        _stmt_stack[-1].append(value_756)
                                                                        local_t2p_l89_8ab40717a2_756 = value_756
                                                                        _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_756)
                                                                    value_758 = local_t2p_l89_8ab40717a2_756
                                                                    value_759 = value_758.tag
                                                                    value_760 = value_759 == 0
                                                                    value_761 = value_760
                                                                    if not value_760:
                                                                        value_762 = local_t2p_l89_8ab40717a2_756
                                                                        value_763 = value_762.tag
                                                                        value_764 = value_763 == 1
                                                                        value_761 = value_764
                                                                    if value_761:
                                                                        value_766 = "elementos"
                                                                        value_767 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_766,))
                                                                        _stmt_stack[-1].append(value_767)
                                                                        value_765 = value_767
                                                                    else:
                                                                        value_768 = local_t2p_l89_8ab40717a2_756
                                                                        value_765 = value_768
                                                                    value_769 = _roots.keep(value_765)
                                                                value_770 = _Cell(value_769)
                                                                _stmt_stack[-1].append(value_770)
                                                                value_771 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_770)
                                                                _stmt_stack[-1].append(value_771)
                                                                value_772 = _Cell(value_771)
                                                                _stmt_stack[-1].append(value_772)
                                                                value_773 = ""
                                                                value_774 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_773,))
                                                                _stmt_stack[-1].append(value_774)
                                                                value_775 = _Cell(value_774)
                                                                _stmt_stack[-1].append(value_775)
                                                                value_776 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_772, value_775)
                                                                _stmt_stack[-1].append(value_776)
                                                                value_777 = _Cell(value_776)
                                                                _stmt_stack[-1].append(value_777)
                                                                value_778 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_750, value_777)
                                                                _stmt_stack[-1].append(value_778)
                                                                value_779 = _Cell(value_778)
                                                                _stmt_stack[-1].append(value_779)
                                                                value_780 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_747, value_779)
                                                                _stmt_stack[-1].append(value_780)
                                                                value_781 = _Cell(value_780)
                                                                _stmt_stack[-1].append(value_781)
                                                                value_782 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_708, value_781)
                                                                _stmt_stack[-1].append(value_782)
                                                                raise _Return(value_782)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_783 = "Demasiado pequeno: esperava que "
                                                        value_784 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_783,))
                                                        _stmt_stack[-1].append(value_784)
                                                        value_785 = _Cell(value_784)
                                                        _stmt_stack[-1].append(value_785)
                                                        value_786 = local_t2p_l43_afdf41e8b9_2.get()
                                                        _stmt_stack[-1].append(value_786)
                                                        value_787 = _Cell(value_786)
                                                        _stmt_stack[-1].append(value_787)
                                                        value_788 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_787)
                                                        _stmt_stack[-1].append(value_788)
                                                        value_789 = _Cell(value_788)
                                                        _stmt_stack[-1].append(value_789)
                                                        value_790 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_790)
                                                        value_791 = _Cell(value_790)
                                                        _stmt_stack[-1].append(value_791)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_792 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_792)
                                                                value_793 = _Cell(value_792)
                                                                _stmt_stack[-1].append(value_793)
                                                                value_794 = _Cell("origin")
                                                                _stmt_stack[-1].append(value_794)
                                                                value_795 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_793, value_794)
                                                                _stmt_stack[-1].append(value_795)
                                                                value_796 = _Cell(value_795)
                                                                _stmt_stack[-1].append(value_796)
                                                                value_797 = "definite"
                                                                value_798 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_797,))
                                                                _stmt_stack[-1].append(value_798)
                                                                value_799 = _Cell(value_798)
                                                                _stmt_stack[-1].append(value_799)
                                                                value_800 = _roots.keep(_Vector([value_796, value_799], 2))
                                                                local_t2p_l90_7eadb0def4_800 = _roots.bind(_Cell(value_800))
                                                            value_802 = _roots.keep(local_t2p_l90_7eadb0def4_800)
                                                            value_803 = value_802
                                                        value_804 = _Cell(value_803)
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = _Cell("translateOriginWithArticle")
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = _Cell(True)
                                                        _stmt_stack[-1].append(value_806)
                                                        value_807 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_789, value_791, value_804, value_805, value_806)
                                                        _stmt_stack[-1].append(value_807)
                                                        value_808 = _Cell(value_807)
                                                        _stmt_stack[-1].append(value_808)
                                                        value_809 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_808)
                                                        _stmt_stack[-1].append(value_809)
                                                        value_810 = _Cell(value_809)
                                                        _stmt_stack[-1].append(value_810)
                                                        value_811 = " fosse "
                                                        value_812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_811,))
                                                        _stmt_stack[-1].append(value_812)
                                                        value_813 = _Cell(value_812)
                                                        _stmt_stack[-1].append(value_813)
                                                        value_814 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_810, value_813)
                                                        _stmt_stack[-1].append(value_814)
                                                        value_815 = _Cell(value_814)
                                                        _stmt_stack[-1].append(value_815)
                                                        value_816 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_785, value_815)
                                                        _stmt_stack[-1].append(value_816)
                                                        value_817 = _Cell(value_816)
                                                        _stmt_stack[-1].append(value_817)
                                                        value_818 = local_t2p_l81_ac80d6242e_617
                                                        value_819 = _Cell(value_818)
                                                        _stmt_stack[-1].append(value_819)
                                                        value_820 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_819)
                                                        _stmt_stack[-1].append(value_820)
                                                        value_821 = _Cell(value_820)
                                                        _stmt_stack[-1].append(value_821)
                                                        value_822 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_821)
                                                        _stmt_stack[-1].append(value_822)
                                                        value_823 = _Cell(value_822)
                                                        _stmt_stack[-1].append(value_823)
                                                        value_824 = " "
                                                        value_825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_824,))
                                                        _stmt_stack[-1].append(value_825)
                                                        value_826 = _Cell(value_825)
                                                        _stmt_stack[-1].append(value_826)
                                                        value_827 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_823, value_826)
                                                        _stmt_stack[-1].append(value_827)
                                                        value_828 = _Cell(value_827)
                                                        _stmt_stack[-1].append(value_828)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_829 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_829)
                                                                value_830 = _Cell(value_829)
                                                                _stmt_stack[-1].append(value_830)
                                                                value_831 = _Cell("minimum")
                                                                _stmt_stack[-1].append(value_831)
                                                                value_832 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_830, value_831)
                                                                _stmt_stack[-1].append(value_832)
                                                                local_t2p_l91_73f9084c56_832 = value_832
                                                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_832)
                                                            with _roots.heap.statement_context:
                                                                value_834 = local_t2p_l91_73f9084c56_832
                                                                value_835 = _Cell(value_834)
                                                                _stmt_stack[-1].append(value_835)
                                                                value_836 = "toString"
                                                                value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_836,))
                                                                _stmt_stack[-1].append(value_837)
                                                                value_838 = _Cell(value_837)
                                                                _stmt_stack[-1].append(value_838)
                                                                value_839 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_835, value_838)
                                                                _stmt_stack[-1].append(value_839)
                                                                local_t2p_l92_887e886a3b_839 = value_839
                                                                _roots.scopes[-1].append(local_t2p_l92_887e886a3b_839)
                                                            with _roots.heap.statement_context:
                                                                value_841 = local_t2p_l91_73f9084c56_832
                                                                value_842 = _Cell(value_841)
                                                                _stmt_stack[-1].append(value_842)
                                                                value_843 = local_t2p_l92_887e886a3b_839
                                                                value_844 = _Cell(value_843)
                                                                _stmt_stack[-1].append(value_844)
                                                                value_845 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_842, value_844)
                                                                _stmt_stack[-1].append(value_845)
                                                                local_t2p_l93_bae8f70828_845 = value_845
                                                                _roots.scopes[-1].append(local_t2p_l93_bae8f70828_845)
                                                            value_847 = local_t2p_l93_bae8f70828_845
                                                            value_848 = _Cell(value_847)
                                                            _stmt_stack[-1].append(value_848)
                                                            value_849 = local_t2p_l91_73f9084c56_832
                                                            value_850 = _Cell(value_849)
                                                            _stmt_stack[-1].append(value_850)
                                                            value_851 = local_t2p_l92_887e886a3b_839
                                                            value_852 = _Cell(value_851)
                                                            _stmt_stack[-1].append(value_852)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_853 = _Vector([], 0)
                                                                    local_t2p_l94_457d2acd90_853 = _roots.bind(_Cell(value_853))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_855 = _roots.keep(local_t2p_l94_457d2acd90_853)
                                                                value_856 = value_855
                                                            value_857 = _Cell(value_856)
                                                            _stmt_stack[-1].append(value_857)
                                                            value_858 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_848, value_850, value_852, value_857)
                                                            _stmt_stack[-1].append(value_858)
                                                            value_859 = value_858
                                                        value_860 = _Cell(value_859)
                                                        _stmt_stack[-1].append(value_860)
                                                        value_861 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_860)
                                                        _stmt_stack[-1].append(value_861)
                                                        value_862 = _Cell(value_861)
                                                        _stmt_stack[-1].append(value_862)
                                                        value_863 = ""
                                                        value_864 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_863,))
                                                        _stmt_stack[-1].append(value_864)
                                                        value_865 = _Cell(value_864)
                                                        _stmt_stack[-1].append(value_865)
                                                        value_866 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_862, value_865)
                                                        _stmt_stack[-1].append(value_866)
                                                        value_867 = _Cell(value_866)
                                                        _stmt_stack[-1].append(value_867)
                                                        value_868 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_828, value_867)
                                                        _stmt_stack[-1].append(value_868)
                                                        value_869 = _Cell(value_868)
                                                        _stmt_stack[-1].append(value_869)
                                                        value_870 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_817, value_869)
                                                        _stmt_stack[-1].append(value_870)
                                                        raise _Return(value_870)
                                        value_614()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_871 = local_t2p_l49_dfa465f779_12
                                    value_872 = value_871 <= 4
                                    if value_872:
                                        def value_873():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_874 = _Cell("_issue")
                                                        _stmt_stack[-1].append(value_874)
                                                        value_875 = _Cell(False)
                                                        _stmt_stack[-1].append(value_875)
                                                        value_876 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_874, value_875)
                                                        _stmt_stack[-1].append(value_876)
                                                        local_t2p_l95_83189293b8_876 = value_876
                                                        _roots.scopes[-1].append(local_t2p_l95_83189293b8_876)
                                                    with _roots.heap.statement_context:
                                                        value_878 = local_t2p_l95_83189293b8_876
                                                        value_879 = _Cell(value_878)
                                                        _stmt_stack[-1].append(value_879)
                                                        value_880 = local_t2p_l47_e24738c294_6.get()
                                                        _stmt_stack[-1].append(value_880)
                                                        value_881 = _Cell(value_880)
                                                        _stmt_stack[-1].append(value_881)
                                                        value_882 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_879, value_881)
                                                    with _roots.heap.statement_context:
                                                        value_883 = local_t2p_l95_83189293b8_876
                                                        value_884 = _Cell(value_883)
                                                        _stmt_stack[-1].append(value_884)
                                                        value_885 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_884)
                                                        _stmt_stack[-1].append(value_885)
                                                        value_886 = _Cell(value_885)
                                                        _stmt_stack[-1].append(value_886)
                                                        value_887 = _Cell("format")
                                                        _stmt_stack[-1].append(value_887)
                                                        value_888 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_886, value_887)
                                                        _stmt_stack[-1].append(value_888)
                                                        value_889 = _Cell(value_888)
                                                        _stmt_stack[-1].append(value_889)
                                                        value_890 = "starts_with"
                                                        value_891 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_890,))
                                                        _stmt_stack[-1].append(value_891)
                                                        value_892 = _Cell(value_891)
                                                        _stmt_stack[-1].append(value_892)
                                                        value_893 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_889, value_892)
                                                        value_894 = value_893
                                                        value_895 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_894,))
                                                        _stmt_stack[-1].append(value_895)
                                                        value_896 = _Cell(value_895)
                                                        _stmt_stack[-1].append(value_896)
                                                        value_897 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_896)
                                                        if value_897:
                                                            with _roots.heap.statement_context:
                                                                value_898 = "Texto inválido: deve começar por \""
                                                                value_899 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_898,))
                                                                _stmt_stack[-1].append(value_899)
                                                                value_900 = _Cell(value_899)
                                                                _stmt_stack[-1].append(value_900)
                                                                value_901 = local_t2p_l95_83189293b8_876
                                                                value_902 = _Cell(value_901)
                                                                _stmt_stack[-1].append(value_902)
                                                                value_903 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_902)
                                                                _stmt_stack[-1].append(value_903)
                                                                value_904 = _Cell(value_903)
                                                                _stmt_stack[-1].append(value_904)
                                                                value_905 = _Cell("prefix")
                                                                _stmt_stack[-1].append(value_905)
                                                                value_906 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_904, value_905)
                                                                _stmt_stack[-1].append(value_906)
                                                                value_907 = _Cell(value_906)
                                                                _stmt_stack[-1].append(value_907)
                                                                value_908 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_907)
                                                                _stmt_stack[-1].append(value_908)
                                                                value_909 = _Cell(value_908)
                                                                _stmt_stack[-1].append(value_909)
                                                                value_910 = "\""
                                                                value_911 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_910,))
                                                                _stmt_stack[-1].append(value_911)
                                                                value_912 = _Cell(value_911)
                                                                _stmt_stack[-1].append(value_912)
                                                                value_913 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_909, value_912)
                                                                _stmt_stack[-1].append(value_913)
                                                                value_914 = _Cell(value_913)
                                                                _stmt_stack[-1].append(value_914)
                                                                value_915 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_900, value_914)
                                                                _stmt_stack[-1].append(value_915)
                                                                raise _Return(value_915)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_916 = local_t2p_l95_83189293b8_876
                                                        value_917 = _Cell(value_916)
                                                        _stmt_stack[-1].append(value_917)
                                                        value_918 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_917)
                                                        _stmt_stack[-1].append(value_918)
                                                        value_919 = _Cell(value_918)
                                                        _stmt_stack[-1].append(value_919)
                                                        value_920 = _Cell("format")
                                                        _stmt_stack[-1].append(value_920)
                                                        value_921 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_919, value_920)
                                                        _stmt_stack[-1].append(value_921)
                                                        value_922 = _Cell(value_921)
                                                        _stmt_stack[-1].append(value_922)
                                                        value_923 = "ends_with"
                                                        value_924 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_923,))
                                                        _stmt_stack[-1].append(value_924)
                                                        value_925 = _Cell(value_924)
                                                        _stmt_stack[-1].append(value_925)
                                                        value_926 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_922, value_925)
                                                        value_927 = value_926
                                                        value_928 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_927,))
                                                        _stmt_stack[-1].append(value_928)
                                                        value_929 = _Cell(value_928)
                                                        _stmt_stack[-1].append(value_929)
                                                        value_930 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_929)
                                                        if value_930:
                                                            with _roots.heap.statement_context:
                                                                value_931 = "Texto inválido: deve terminar em \""
                                                                value_932 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_931,))
                                                                _stmt_stack[-1].append(value_932)
                                                                value_933 = _Cell(value_932)
                                                                _stmt_stack[-1].append(value_933)
                                                                value_934 = local_t2p_l95_83189293b8_876
                                                                value_935 = _Cell(value_934)
                                                                _stmt_stack[-1].append(value_935)
                                                                value_936 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_935)
                                                                _stmt_stack[-1].append(value_936)
                                                                value_937 = _Cell(value_936)
                                                                _stmt_stack[-1].append(value_937)
                                                                value_938 = _Cell("suffix")
                                                                _stmt_stack[-1].append(value_938)
                                                                value_939 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_937, value_938)
                                                                _stmt_stack[-1].append(value_939)
                                                                value_940 = _Cell(value_939)
                                                                _stmt_stack[-1].append(value_940)
                                                                value_941 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_940)
                                                                _stmt_stack[-1].append(value_941)
                                                                value_942 = _Cell(value_941)
                                                                _stmt_stack[-1].append(value_942)
                                                                value_943 = "\""
                                                                value_944 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_943,))
                                                                _stmt_stack[-1].append(value_944)
                                                                value_945 = _Cell(value_944)
                                                                _stmt_stack[-1].append(value_945)
                                                                value_946 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_942, value_945)
                                                                _stmt_stack[-1].append(value_946)
                                                                value_947 = _Cell(value_946)
                                                                _stmt_stack[-1].append(value_947)
                                                                value_948 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_933, value_947)
                                                                _stmt_stack[-1].append(value_948)
                                                                raise _Return(value_948)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_949 = local_t2p_l95_83189293b8_876
                                                        value_950 = _Cell(value_949)
                                                        _stmt_stack[-1].append(value_950)
                                                        value_951 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_950)
                                                        _stmt_stack[-1].append(value_951)
                                                        value_952 = _Cell(value_951)
                                                        _stmt_stack[-1].append(value_952)
                                                        value_953 = _Cell("format")
                                                        _stmt_stack[-1].append(value_953)
                                                        value_954 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_952, value_953)
                                                        _stmt_stack[-1].append(value_954)
                                                        value_955 = _Cell(value_954)
                                                        _stmt_stack[-1].append(value_955)
                                                        value_956 = "includes"
                                                        value_957 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_956,))
                                                        _stmt_stack[-1].append(value_957)
                                                        value_958 = _Cell(value_957)
                                                        _stmt_stack[-1].append(value_958)
                                                        value_959 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_955, value_958)
                                                        value_960 = value_959
                                                        value_961 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_960,))
                                                        _stmt_stack[-1].append(value_961)
                                                        value_962 = _Cell(value_961)
                                                        _stmt_stack[-1].append(value_962)
                                                        value_963 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_962)
                                                        if value_963:
                                                            with _roots.heap.statement_context:
                                                                value_964 = "Texto inválido: deve incluir \""
                                                                value_965 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_964,))
                                                                _stmt_stack[-1].append(value_965)
                                                                value_966 = _Cell(value_965)
                                                                _stmt_stack[-1].append(value_966)
                                                                value_967 = local_t2p_l95_83189293b8_876
                                                                value_968 = _Cell(value_967)
                                                                _stmt_stack[-1].append(value_968)
                                                                value_969 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_968)
                                                                _stmt_stack[-1].append(value_969)
                                                                value_970 = _Cell(value_969)
                                                                _stmt_stack[-1].append(value_970)
                                                                value_971 = _Cell("includes")
                                                                _stmt_stack[-1].append(value_971)
                                                                value_972 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_970, value_971)
                                                                _stmt_stack[-1].append(value_972)
                                                                value_973 = _Cell(value_972)
                                                                _stmt_stack[-1].append(value_973)
                                                                value_974 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_973)
                                                                _stmt_stack[-1].append(value_974)
                                                                value_975 = _Cell(value_974)
                                                                _stmt_stack[-1].append(value_975)
                                                                value_976 = "\""
                                                                value_977 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_976,))
                                                                _stmt_stack[-1].append(value_977)
                                                                value_978 = _Cell(value_977)
                                                                _stmt_stack[-1].append(value_978)
                                                                value_979 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_975, value_978)
                                                                _stmt_stack[-1].append(value_979)
                                                                value_980 = _Cell(value_979)
                                                                _stmt_stack[-1].append(value_980)
                                                                value_981 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_966, value_980)
                                                                _stmt_stack[-1].append(value_981)
                                                                raise _Return(value_981)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_982 = local_t2p_l95_83189293b8_876
                                                        value_983 = _Cell(value_982)
                                                        _stmt_stack[-1].append(value_983)
                                                        value_984 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_983)
                                                        _stmt_stack[-1].append(value_984)
                                                        value_985 = _Cell(value_984)
                                                        _stmt_stack[-1].append(value_985)
                                                        value_986 = _Cell("format")
                                                        _stmt_stack[-1].append(value_986)
                                                        value_987 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_985, value_986)
                                                        _stmt_stack[-1].append(value_987)
                                                        value_988 = _Cell(value_987)
                                                        _stmt_stack[-1].append(value_988)
                                                        value_989 = "regex"
                                                        value_990 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_989,))
                                                        _stmt_stack[-1].append(value_990)
                                                        value_991 = _Cell(value_990)
                                                        _stmt_stack[-1].append(value_991)
                                                        value_992 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_988, value_991)
                                                        value_993 = value_992
                                                        value_994 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_993,))
                                                        _stmt_stack[-1].append(value_994)
                                                        value_995 = _Cell(value_994)
                                                        _stmt_stack[-1].append(value_995)
                                                        value_996 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_995)
                                                        if value_996:
                                                            with _roots.heap.statement_context:
                                                                value_997 = "Texto inválido: deve corresponder ao padrão "
                                                                value_998 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_997,))
                                                                _stmt_stack[-1].append(value_998)
                                                                value_999 = _Cell(value_998)
                                                                _stmt_stack[-1].append(value_999)
                                                                value_1000 = local_t2p_l95_83189293b8_876
                                                                value_1001 = _Cell(value_1000)
                                                                _stmt_stack[-1].append(value_1001)
                                                                value_1002 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1001)
                                                                _stmt_stack[-1].append(value_1002)
                                                                value_1003 = _Cell(value_1002)
                                                                _stmt_stack[-1].append(value_1003)
                                                                value_1004 = _Cell("pattern")
                                                                _stmt_stack[-1].append(value_1004)
                                                                value_1005 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1003, value_1004)
                                                                _stmt_stack[-1].append(value_1005)
                                                                value_1006 = _Cell(value_1005)
                                                                _stmt_stack[-1].append(value_1006)
                                                                value_1007 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1006)
                                                                _stmt_stack[-1].append(value_1007)
                                                                value_1008 = _Cell(value_1007)
                                                                _stmt_stack[-1].append(value_1008)
                                                                value_1009 = ""
                                                                value_1010 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1009,))
                                                                _stmt_stack[-1].append(value_1010)
                                                                value_1011 = _Cell(value_1010)
                                                                _stmt_stack[-1].append(value_1011)
                                                                value_1012 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1008, value_1011)
                                                                _stmt_stack[-1].append(value_1012)
                                                                value_1013 = _Cell(value_1012)
                                                                _stmt_stack[-1].append(value_1013)
                                                                value_1014 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_999, value_1013)
                                                                _stmt_stack[-1].append(value_1014)
                                                                raise _Return(value_1014)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        value_1015 = "Formato d"
                                                        value_1016 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1015,))
                                                        _stmt_stack[-1].append(value_1016)
                                                        value_1017 = _Cell(value_1016)
                                                        _stmt_stack[-1].append(value_1017)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1018 = local_t2p_l42_cf6373f4d7_1.get()
                                                                _stmt_stack[-1].append(value_1018)
                                                                value_1019 = _Cell(value_1018)
                                                                _stmt_stack[-1].append(value_1019)
                                                                value_1020 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1019)
                                                                _stmt_stack[-1].append(value_1020)
                                                                value_1021 = _Cell(value_1020)
                                                                _stmt_stack[-1].append(value_1021)
                                                                value_1022 = local_t2p_l95_83189293b8_876
                                                                value_1023 = _Cell(value_1022)
                                                                _stmt_stack[-1].append(value_1023)
                                                                value_1024 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1023)
                                                                _stmt_stack[-1].append(value_1024)
                                                                value_1025 = _Cell(value_1024)
                                                                _stmt_stack[-1].append(value_1025)
                                                                value_1026 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1026)
                                                                value_1027 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1025, value_1026)
                                                                _stmt_stack[-1].append(value_1027)
                                                                value_1028 = _Cell(value_1027)
                                                                _stmt_stack[-1].append(value_1028)
                                                                value_1029 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_1021, value_1028)
                                                                _stmt_stack[-1].append(value_1029)
                                                                local_t2p_l96_15cb31a92e_1029 = value_1029
                                                                _roots.scopes[-1].append(local_t2p_l96_15cb31a92e_1029)
                                                            value_1031 = local_t2p_l96_15cb31a92e_1029
                                                            value_1032 = value_1031.tag
                                                            value_1033 = value_1032 == 0
                                                            value_1034 = value_1033
                                                            if not value_1033:
                                                                value_1035 = local_t2p_l96_15cb31a92e_1029
                                                                value_1036 = value_1035.tag
                                                                value_1037 = value_1036 == 1
                                                                value_1034 = value_1037
                                                            if value_1034:
                                                                value_1039 = local_t2p_l47_e24738c294_6.get()
                                                                _stmt_stack[-1].append(value_1039)
                                                                value_1040 = _Cell(value_1039)
                                                                _stmt_stack[-1].append(value_1040)
                                                                value_1041 = _Cell("format")
                                                                _stmt_stack[-1].append(value_1041)
                                                                value_1042 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1040, value_1041)
                                                                _stmt_stack[-1].append(value_1042)
                                                                value_1038 = value_1042
                                                            else:
                                                                value_1043 = local_t2p_l96_15cb31a92e_1029
                                                                value_1038 = value_1043
                                                            value_1044 = _roots.keep(value_1038)
                                                        value_1045 = _Cell(value_1044)
                                                        _stmt_stack[-1].append(value_1045)
                                                        value_1046 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1045)
                                                        _stmt_stack[-1].append(value_1046)
                                                        value_1047 = _Cell(value_1046)
                                                        _stmt_stack[-1].append(value_1047)
                                                        value_1048 = " inválido"
                                                        value_1049 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1048,))
                                                        _stmt_stack[-1].append(value_1049)
                                                        value_1050 = _Cell(value_1049)
                                                        _stmt_stack[-1].append(value_1050)
                                                        value_1051 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1047, value_1050)
                                                        _stmt_stack[-1].append(value_1051)
                                                        value_1052 = _Cell(value_1051)
                                                        _stmt_stack[-1].append(value_1052)
                                                        value_1053 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1017, value_1052)
                                                        _stmt_stack[-1].append(value_1053)
                                                        raise _Return(value_1053)
                                        value_873()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1054 = local_t2p_l49_dfa465f779_12
                                    value_1055 = value_1054 <= 5
                                    if value_1055:
                                        def value_1056():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1057 = "Número inválido: deve ser múltiplo de "
                                                value_1058 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1057,))
                                                _stmt_stack[-1].append(value_1058)
                                                value_1059 = _Cell(value_1058)
                                                _stmt_stack[-1].append(value_1059)
                                                value_1060 = local_t2p_l47_e24738c294_6.get()
                                                _stmt_stack[-1].append(value_1060)
                                                value_1061 = _Cell(value_1060)
                                                _stmt_stack[-1].append(value_1061)
                                                value_1062 = _Cell("divisor")
                                                _stmt_stack[-1].append(value_1062)
                                                value_1063 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1061, value_1062)
                                                _stmt_stack[-1].append(value_1063)
                                                value_1064 = _Cell(value_1063)
                                                _stmt_stack[-1].append(value_1064)
                                                value_1065 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1064)
                                                _stmt_stack[-1].append(value_1065)
                                                value_1066 = _Cell(value_1065)
                                                _stmt_stack[-1].append(value_1066)
                                                value_1067 = ""
                                                value_1068 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1067,))
                                                _stmt_stack[-1].append(value_1068)
                                                value_1069 = _Cell(value_1068)
                                                _stmt_stack[-1].append(value_1069)
                                                value_1070 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1066, value_1069)
                                                _stmt_stack[-1].append(value_1070)
                                                value_1071 = _Cell(value_1070)
                                                _stmt_stack[-1].append(value_1071)
                                                value_1072 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1059, value_1071)
                                                _stmt_stack[-1].append(value_1072)
                                                raise _Return(value_1072)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1056()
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
                                    value_1073 = local_t2p_l49_dfa465f779_12
                                    value_1074 = value_1073 <= 6
                                    if value_1074:
                                        def value_1075():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1076 = _Cell("plural")
                                                        _stmt_stack[-1].append(value_1076)
                                                        value_1077 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1077)
                                                        value_1078 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1076, value_1077)
                                                        _stmt_stack[-1].append(value_1078)
                                                        local_t2p_l97_710aa6b62f_1078 = value_1078
                                                        _roots.scopes[-1].append(local_t2p_l97_710aa6b62f_1078)
                                                    with _roots.heap.statement_context:
                                                        value_1080 = local_t2p_l97_710aa6b62f_1078
                                                        value_1081 = _Cell(value_1080)
                                                        _stmt_stack[-1].append(value_1081)
                                                        value_1082 = local_t2p_l47_e24738c294_6.get()
                                                        _stmt_stack[-1].append(value_1082)
                                                        value_1083 = _Cell(value_1082)
                                                        _stmt_stack[-1].append(value_1083)
                                                        value_1084 = _Cell("keys")
                                                        _stmt_stack[-1].append(value_1084)
                                                        value_1085 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1083, value_1084)
                                                        _stmt_stack[-1].append(value_1085)
                                                        value_1086 = _Cell(value_1085)
                                                        _stmt_stack[-1].append(value_1086)
                                                        value_1087 = _Cell("length")
                                                        _stmt_stack[-1].append(value_1087)
                                                        value_1088 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1086, value_1087)
                                                        _stmt_stack[-1].append(value_1088)
                                                        value_1089 = _Cell(value_1088)
                                                        _stmt_stack[-1].append(value_1089)
                                                        value_1090 = 1.0
                                                        value_1091 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1090,))
                                                        _stmt_stack[-1].append(value_1091)
                                                        value_1092 = _Cell(value_1091)
                                                        _stmt_stack[-1].append(value_1092)
                                                        value_1093 = _Cell("Gt")
                                                        _stmt_stack[-1].append(value_1093)
                                                        value_1094 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1089, value_1092, value_1093)
                                                        value_1095 = value_1094
                                                        value_1096 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1095,))
                                                        _stmt_stack[-1].append(value_1096)
                                                        value_1097 = _Cell(value_1096)
                                                        _stmt_stack[-1].append(value_1097)
                                                        value_1098 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1097)
                                                        if value_1098:
                                                            value_1100 = "s"
                                                            value_1101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1100,))
                                                            _stmt_stack[-1].append(value_1101)
                                                            value_1099 = value_1101
                                                        else:
                                                            value_1102 = ""
                                                            value_1103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1102,))
                                                            _stmt_stack[-1].append(value_1103)
                                                            value_1099 = value_1103
                                                        value_1104 = _Cell(value_1099)
                                                        _stmt_stack[-1].append(value_1104)
                                                        value_1105 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1081, value_1104)
                                                    with _roots.heap.statement_context:
                                                        value_1106 = "Chave"
                                                        value_1107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1106,))
                                                        _stmt_stack[-1].append(value_1107)
                                                        value_1108 = _Cell(value_1107)
                                                        _stmt_stack[-1].append(value_1108)
                                                        value_1109 = local_t2p_l97_710aa6b62f_1078
                                                        value_1110 = _Cell(value_1109)
                                                        _stmt_stack[-1].append(value_1110)
                                                        value_1111 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1110)
                                                        _stmt_stack[-1].append(value_1111)
                                                        value_1112 = _Cell(value_1111)
                                                        _stmt_stack[-1].append(value_1112)
                                                        value_1113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1112)
                                                        _stmt_stack[-1].append(value_1113)
                                                        value_1114 = _Cell(value_1113)
                                                        _stmt_stack[-1].append(value_1114)
                                                        value_1115 = " inválida"
                                                        value_1116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1115,))
                                                        _stmt_stack[-1].append(value_1116)
                                                        value_1117 = _Cell(value_1116)
                                                        _stmt_stack[-1].append(value_1117)
                                                        value_1118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1114, value_1117)
                                                        _stmt_stack[-1].append(value_1118)
                                                        value_1119 = _Cell(value_1118)
                                                        _stmt_stack[-1].append(value_1119)
                                                        value_1120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1108, value_1119)
                                                        _stmt_stack[-1].append(value_1120)
                                                        value_1121 = _Cell(value_1120)
                                                        _stmt_stack[-1].append(value_1121)
                                                        value_1122 = local_t2p_l97_710aa6b62f_1078
                                                        value_1123 = _Cell(value_1122)
                                                        _stmt_stack[-1].append(value_1123)
                                                        value_1124 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1123)
                                                        _stmt_stack[-1].append(value_1124)
                                                        value_1125 = _Cell(value_1124)
                                                        _stmt_stack[-1].append(value_1125)
                                                        value_1126 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1125)
                                                        _stmt_stack[-1].append(value_1126)
                                                        value_1127 = _Cell(value_1126)
                                                        _stmt_stack[-1].append(value_1127)
                                                        value_1128 = ": "
                                                        value_1129 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1128,))
                                                        _stmt_stack[-1].append(value_1129)
                                                        value_1130 = _Cell(value_1129)
                                                        _stmt_stack[-1].append(value_1130)
                                                        value_1131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1127, value_1130)
                                                        _stmt_stack[-1].append(value_1131)
                                                        value_1132 = _Cell(value_1131)
                                                        _stmt_stack[-1].append(value_1132)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1133 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_1133)
                                                                value_1134 = _Cell(value_1133)
                                                                _stmt_stack[-1].append(value_1134)
                                                                value_1135 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_1134)
                                                                _stmt_stack[-1].append(value_1135)
                                                                local_t2p_l98_fb80d8a83a_1135 = value_1135
                                                                _roots.scopes[-1].append(local_t2p_l98_fb80d8a83a_1135)
                                                            with _roots.heap.statement_context:
                                                                value_1137 = local_t2p_l98_fb80d8a83a_1135
                                                                value_1138 = _Cell(value_1137)
                                                                _stmt_stack[-1].append(value_1138)
                                                                value_1139 = "joinValues"
                                                                value_1140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1139,))
                                                                _stmt_stack[-1].append(value_1140)
                                                                value_1141 = _Cell(value_1140)
                                                                _stmt_stack[-1].append(value_1141)
                                                                value_1142 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1138, value_1141)
                                                                _stmt_stack[-1].append(value_1142)
                                                                local_t2p_l99_92f082e013_1142 = value_1142
                                                                _roots.scopes[-1].append(local_t2p_l99_92f082e013_1142)
                                                            with _roots.heap.statement_context:
                                                                value_1144 = local_t2p_l98_fb80d8a83a_1135
                                                                value_1145 = _Cell(value_1144)
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = local_t2p_l99_92f082e013_1142
                                                                value_1147 = _Cell(value_1146)
                                                                _stmt_stack[-1].append(value_1147)
                                                                value_1148 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1145, value_1147)
                                                                _stmt_stack[-1].append(value_1148)
                                                                local_t2p_l100_b145b592de_1148 = value_1148
                                                                _roots.scopes[-1].append(local_t2p_l100_b145b592de_1148)
                                                            value_1150 = local_t2p_l100_b145b592de_1148
                                                            value_1151 = _Cell(value_1150)
                                                            _stmt_stack[-1].append(value_1151)
                                                            value_1152 = local_t2p_l98_fb80d8a83a_1135
                                                            value_1153 = _Cell(value_1152)
                                                            _stmt_stack[-1].append(value_1153)
                                                            value_1154 = local_t2p_l99_92f082e013_1142
                                                            value_1155 = _Cell(value_1154)
                                                            _stmt_stack[-1].append(value_1155)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1156 = local_t2p_l47_e24738c294_6.get()
                                                                    _stmt_stack[-1].append(value_1156)
                                                                    value_1157 = _Cell(value_1156)
                                                                    _stmt_stack[-1].append(value_1157)
                                                                    value_1158 = _Cell("keys")
                                                                    _stmt_stack[-1].append(value_1158)
                                                                    value_1159 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1157, value_1158)
                                                                    _stmt_stack[-1].append(value_1159)
                                                                    value_1160 = _Cell(value_1159)
                                                                    _stmt_stack[-1].append(value_1160)
                                                                    value_1161 = ", "
                                                                    value_1162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1161,))
                                                                    _stmt_stack[-1].append(value_1162)
                                                                    value_1163 = _Cell(value_1162)
                                                                    _stmt_stack[-1].append(value_1163)
                                                                    value_1164 = _roots.keep(_Vector([value_1160, value_1163], 2))
                                                                    local_t2p_l101_11840e347f_1164 = _roots.bind(_Cell(value_1164))
                                                                value_1166 = _roots.keep(local_t2p_l101_11840e347f_1164)
                                                                value_1167 = value_1166
                                                            value_1168 = _Cell(value_1167)
                                                            _stmt_stack[-1].append(value_1168)
                                                            value_1169 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1151, value_1153, value_1155, value_1168)
                                                            _stmt_stack[-1].append(value_1169)
                                                            value_1170 = value_1169
                                                        value_1171 = _Cell(value_1170)
                                                        _stmt_stack[-1].append(value_1171)
                                                        value_1172 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1171)
                                                        _stmt_stack[-1].append(value_1172)
                                                        value_1173 = _Cell(value_1172)
                                                        _stmt_stack[-1].append(value_1173)
                                                        value_1174 = ""
                                                        value_1175 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1174,))
                                                        _stmt_stack[-1].append(value_1175)
                                                        value_1176 = _Cell(value_1175)
                                                        _stmt_stack[-1].append(value_1176)
                                                        value_1177 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1173, value_1176)
                                                        _stmt_stack[-1].append(value_1177)
                                                        value_1178 = _Cell(value_1177)
                                                        _stmt_stack[-1].append(value_1178)
                                                        value_1179 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1132, value_1178)
                                                        _stmt_stack[-1].append(value_1179)
                                                        value_1180 = _Cell(value_1179)
                                                        _stmt_stack[-1].append(value_1180)
                                                        value_1181 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1121, value_1180)
                                                        _stmt_stack[-1].append(value_1181)
                                                        raise _Return(value_1181)
                                        value_1075()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1182 = local_t2p_l49_dfa465f779_12
                                    value_1183 = value_1182 <= 7
                                    if value_1183:
                                        def value_1184():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                value_1185 = "Entrada inválida n"
                                                value_1186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1185,))
                                                _stmt_stack[-1].append(value_1186)
                                                value_1187 = _Cell(value_1186)
                                                _stmt_stack[-1].append(value_1187)
                                                value_1188 = local_t2p_l43_afdf41e8b9_2.get()
                                                _stmt_stack[-1].append(value_1188)
                                                value_1189 = _Cell(value_1188)
                                                _stmt_stack[-1].append(value_1189)
                                                value_1190 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1189)
                                                _stmt_stack[-1].append(value_1190)
                                                value_1191 = _Cell(value_1190)
                                                _stmt_stack[-1].append(value_1191)
                                                value_1192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1192)
                                                value_1193 = _Cell(value_1192)
                                                _stmt_stack[-1].append(value_1193)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1194 = local_t2p_l47_e24738c294_6.get()
                                                        _stmt_stack[-1].append(value_1194)
                                                        value_1195 = _Cell(value_1194)
                                                        _stmt_stack[-1].append(value_1195)
                                                        value_1196 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1196)
                                                        value_1197 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1195, value_1196)
                                                        _stmt_stack[-1].append(value_1197)
                                                        value_1198 = _Cell(value_1197)
                                                        _stmt_stack[-1].append(value_1198)
                                                        value_1199 = "definite"
                                                        value_1200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1199,))
                                                        _stmt_stack[-1].append(value_1200)
                                                        value_1201 = _Cell(value_1200)
                                                        _stmt_stack[-1].append(value_1201)
                                                        value_1202 = _roots.keep(_Vector([value_1198, value_1201], 2))
                                                        local_t2p_l102_cfdbf1cea5_1202 = _roots.bind(_Cell(value_1202))
                                                    value_1204 = _roots.keep(local_t2p_l102_cfdbf1cea5_1202)
                                                    value_1205 = value_1204
                                                value_1206 = _Cell(value_1205)
                                                _stmt_stack[-1].append(value_1206)
                                                value_1207 = _Cell("translateOriginWithArticle")
                                                _stmt_stack[-1].append(value_1207)
                                                value_1208 = _Cell(True)
                                                _stmt_stack[-1].append(value_1208)
                                                value_1209 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1191, value_1193, value_1206, value_1207, value_1208)
                                                _stmt_stack[-1].append(value_1209)
                                                value_1210 = _Cell(value_1209)
                                                _stmt_stack[-1].append(value_1210)
                                                value_1211 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1210)
                                                _stmt_stack[-1].append(value_1211)
                                                value_1212 = _Cell(value_1211)
                                                _stmt_stack[-1].append(value_1212)
                                                value_1213 = ""
                                                value_1214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1213,))
                                                _stmt_stack[-1].append(value_1214)
                                                value_1215 = _Cell(value_1214)
                                                _stmt_stack[-1].append(value_1215)
                                                value_1216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1212, value_1215)
                                                _stmt_stack[-1].append(value_1216)
                                                value_1217 = _Cell(value_1216)
                                                _stmt_stack[-1].append(value_1217)
                                                value_1218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1187, value_1217)
                                                _stmt_stack[-1].append(value_1218)
                                                raise _Return(value_1218)
                                        value_1184()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1219 = local_t2p_l49_dfa465f779_12
                                    value_1220 = value_1219 <= 8
                                    if value_1220:
                                        def value_1221():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1222 = local_t2p_l47_e24738c294_6.get()
                                                        _stmt_stack[-1].append(value_1222)
                                                        value_1223 = _Cell(value_1222)
                                                        _stmt_stack[-1].append(value_1223)
                                                        value_1224 = _Cell("options")
                                                        _stmt_stack[-1].append(value_1224)
                                                        value_1225 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1223, value_1224)
                                                        _stmt_stack[-1].append(value_1225)
                                                        local_t2p_l103_c6600a5705_1225 = _roots.bind(_Cell(value_1225))
                                                    with _roots.heap.statement_context:
                                                        while True:
                                                            try:
                                                                value_1227 = True
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            if not value_1227:
                                                                break
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    value_1228 = local_t2p_l103_c6600a5705_1225.get()
                                                                    _stmt_stack[-1].append(value_1228)
                                                                    value_1229 = _Cell(value_1228)
                                                                    _stmt_stack[-1].append(value_1229)
                                                                    value_1230 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1229)
                                                                    if value_1230:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1231 = _Cell("Array")
                                                                                    _stmt_stack[-1].append(value_1231)
                                                                                    value_1232 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_1232)
                                                                                    value_1233 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1231, value_1232)
                                                                                    _stmt_stack[-1].append(value_1233)
                                                                                    local_t2p_l104_7e36effbcb_1233 = value_1233
                                                                                    _roots.scopes[-1].append(local_t2p_l104_7e36effbcb_1233)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1235 = local_t2p_l104_7e36effbcb_1233
                                                                                    value_1236 = _Cell(value_1235)
                                                                                    _stmt_stack[-1].append(value_1236)
                                                                                    value_1237 = "isArray"
                                                                                    value_1238 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1237,))
                                                                                    _stmt_stack[-1].append(value_1238)
                                                                                    value_1239 = _Cell(value_1238)
                                                                                    _stmt_stack[-1].append(value_1239)
                                                                                    value_1240 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1236, value_1239)
                                                                                    _stmt_stack[-1].append(value_1240)
                                                                                    local_t2p_l105_94afa48e74_1240 = value_1240
                                                                                    _roots.scopes[-1].append(local_t2p_l105_94afa48e74_1240)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1242 = local_t2p_l104_7e36effbcb_1233
                                                                                    value_1243 = _Cell(value_1242)
                                                                                    _stmt_stack[-1].append(value_1243)
                                                                                    value_1244 = local_t2p_l105_94afa48e74_1240
                                                                                    value_1245 = _Cell(value_1244)
                                                                                    _stmt_stack[-1].append(value_1245)
                                                                                    value_1246 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1243, value_1245)
                                                                                    _stmt_stack[-1].append(value_1246)
                                                                                    local_t2p_l106_ce297db04e_1246 = value_1246
                                                                                    _roots.scopes[-1].append(local_t2p_l106_ce297db04e_1246)
                                                                                value_1248 = local_t2p_l106_ce297db04e_1246
                                                                                value_1249 = _Cell(value_1248)
                                                                                _stmt_stack[-1].append(value_1249)
                                                                                value_1250 = local_t2p_l104_7e36effbcb_1233
                                                                                value_1251 = _Cell(value_1250)
                                                                                _stmt_stack[-1].append(value_1251)
                                                                                value_1252 = local_t2p_l105_94afa48e74_1240
                                                                                value_1253 = _Cell(value_1252)
                                                                                _stmt_stack[-1].append(value_1253)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1254 = local_t2p_l47_e24738c294_6.get()
                                                                                        _stmt_stack[-1].append(value_1254)
                                                                                        value_1255 = _Cell(value_1254)
                                                                                        _stmt_stack[-1].append(value_1255)
                                                                                        value_1256 = _Cell("options")
                                                                                        _stmt_stack[-1].append(value_1256)
                                                                                        value_1257 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1255, value_1256)
                                                                                        _stmt_stack[-1].append(value_1257)
                                                                                        value_1258 = _Cell(value_1257)
                                                                                        _stmt_stack[-1].append(value_1258)
                                                                                        value_1259 = _roots.keep(_Vector([value_1258], 1))
                                                                                        local_t2p_l107_4e12ac27c8_1259 = _roots.bind(_Cell(value_1259))
                                                                                    value_1261 = _roots.keep(local_t2p_l107_4e12ac27c8_1259)
                                                                                    value_1262 = value_1261
                                                                                value_1263 = _Cell(value_1262)
                                                                                _stmt_stack[-1].append(value_1263)
                                                                                value_1264 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1249, value_1251, value_1253, value_1263)
                                                                                _stmt_stack[-1].append(value_1264)
                                                                                value_1265 = value_1264
                                                                            local_t2p_l103_c6600a5705_1225.value = value_1265
                                                                    else:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Break()
                                                                with _roots.heap.statement_context:
                                                                    value_1266 = local_t2p_l103_c6600a5705_1225.get()
                                                                    _stmt_stack[-1].append(value_1266)
                                                                    value_1267 = _Cell(value_1266)
                                                                    _stmt_stack[-1].append(value_1267)
                                                                    value_1268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1267)
                                                                    if value_1268:
                                                                        with _roots.heap.statement_context:
                                                                            value_1269 = local_t2p_l47_e24738c294_6.get()
                                                                            _stmt_stack[-1].append(value_1269)
                                                                            value_1270 = _Cell(value_1269)
                                                                            _stmt_stack[-1].append(value_1270)
                                                                            value_1271 = _Cell("options")
                                                                            _stmt_stack[-1].append(value_1271)
                                                                            value_1272 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1270, value_1271)
                                                                            _stmt_stack[-1].append(value_1272)
                                                                            value_1273 = _Cell(value_1272)
                                                                            _stmt_stack[-1].append(value_1273)
                                                                            value_1274 = _Cell("length")
                                                                            _stmt_stack[-1].append(value_1274)
                                                                            value_1275 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1273, value_1274)
                                                                            _stmt_stack[-1].append(value_1275)
                                                                            value_1276 = _Cell(value_1275)
                                                                            _stmt_stack[-1].append(value_1276)
                                                                            value_1277 = 0.0
                                                                            value_1278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_1277,))
                                                                            _stmt_stack[-1].append(value_1278)
                                                                            value_1279 = _Cell(value_1278)
                                                                            _stmt_stack[-1].append(value_1279)
                                                                            value_1280 = _Cell("Gt")
                                                                            _stmt_stack[-1].append(value_1280)
                                                                            value_1281 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_1276, value_1279, value_1280)
                                                                            value_1282 = value_1281
                                                                            value_1283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1282,))
                                                                            _stmt_stack[-1].append(value_1283)
                                                                            local_t2p_l103_c6600a5705_1225.value = value_1283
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
                                                    value_1284 = local_t2p_l103_c6600a5705_1225.get()
                                                    _stmt_stack[-1].append(value_1284)
                                                    value_1285 = value_1284
                                                value_1286 = _Cell(value_1285)
                                                _stmt_stack[-1].append(value_1286)
                                                value_1287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1286)
                                                if value_1287:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1288 = _Cell("opts")
                                                            _stmt_stack[-1].append(value_1288)
                                                            value_1289 = _Cell(False)
                                                            _stmt_stack[-1].append(value_1289)
                                                            value_1290 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1288, value_1289)
                                                            _stmt_stack[-1].append(value_1290)
                                                            local_t2p_l108_d9cd7b3475_1290 = value_1290
                                                            _roots.scopes[-1].append(local_t2p_l108_d9cd7b3475_1290)
                                                        with _roots.heap.statement_context:
                                                            value_1292 = local_t2p_l108_d9cd7b3475_1290
                                                            value_1293 = _Cell(value_1292)
                                                            _stmt_stack[-1].append(value_1293)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1294 = local_t2p_l47_e24738c294_6.get()
                                                                            _stmt_stack[-1].append(value_1294)
                                                                            value_1295 = _Cell(value_1294)
                                                                            _stmt_stack[-1].append(value_1295)
                                                                            value_1296 = _Cell("options")
                                                                            _stmt_stack[-1].append(value_1296)
                                                                            value_1297 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1295, value_1296)
                                                                            _stmt_stack[-1].append(value_1297)
                                                                            local_t2p_l109_9cb708f1bd_1297 = value_1297
                                                                            _roots.scopes[-1].append(local_t2p_l109_9cb708f1bd_1297)
                                                                        with _roots.heap.statement_context:
                                                                            value_1299 = local_t2p_l109_9cb708f1bd_1297
                                                                            value_1300 = _Cell(value_1299)
                                                                            _stmt_stack[-1].append(value_1300)
                                                                            value_1301 = "map"
                                                                            value_1302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1301,))
                                                                            _stmt_stack[-1].append(value_1302)
                                                                            value_1303 = _Cell(value_1302)
                                                                            _stmt_stack[-1].append(value_1303)
                                                                            value_1304 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1300, value_1303)
                                                                            _stmt_stack[-1].append(value_1304)
                                                                            local_t2p_l110_ea352cdc7a_1304 = value_1304
                                                                            _roots.scopes[-1].append(local_t2p_l110_ea352cdc7a_1304)
                                                                        with _roots.heap.statement_context:
                                                                            value_1306 = local_t2p_l109_9cb708f1bd_1297
                                                                            value_1307 = _Cell(value_1306)
                                                                            _stmt_stack[-1].append(value_1307)
                                                                            value_1308 = local_t2p_l110_ea352cdc7a_1304
                                                                            value_1309 = _Cell(value_1308)
                                                                            _stmt_stack[-1].append(value_1309)
                                                                            value_1310 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1307, value_1309)
                                                                            _stmt_stack[-1].append(value_1310)
                                                                            local_t2p_l111_90fcc95819_1310 = value_1310
                                                                            _roots.scopes[-1].append(local_t2p_l111_90fcc95819_1310)
                                                                        value_1312 = local_t2p_l111_90fcc95819_1310
                                                                        value_1313 = _Cell(value_1312)
                                                                        _stmt_stack[-1].append(value_1313)
                                                                        value_1314 = local_t2p_l109_9cb708f1bd_1297
                                                                        value_1315 = _Cell(value_1314)
                                                                        _stmt_stack[-1].append(value_1315)
                                                                        value_1316 = local_t2p_l110_ea352cdc7a_1304
                                                                        value_1317 = _Cell(value_1316)
                                                                        _stmt_stack[-1].append(value_1317)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_1318 = _Cell("")
                                                                                _stmt_stack[-1].append(value_1318)
                                                                                value_1319 = _Cell(1.0)
                                                                                _stmt_stack[-1].append(value_1319)
                                                                                value_1320 = _Cell("(o) => `'${o}'`")
                                                                                _stmt_stack[-1].append(value_1320)
                                                                                value_1321 = _Cell(False)
                                                                                _stmt_stack[-1].append(value_1321)
                                                                                value_1322 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_1322)
                                                                                def value_1323():
                                                                                    def invoke(argument0, argument1, argument2, argument3):
                                                                                        return fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                                    def clone():
                                                                                        return value_1323()
                                                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_aef03c74a0), (state, ))
                                                                                value_1324 = _roots.keep(value_1323())
                                                                                value_1325 = _Cell(value_1324)
                                                                                _stmt_stack[-1].append(value_1325)
                                                                                value_1326 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1318, value_1319, value_1320, value_1321, value_1322, value_1325)
                                                                                _stmt_stack[-1].append(value_1326)
                                                                                value_1327 = _Cell(value_1326)
                                                                                _stmt_stack[-1].append(value_1327)
                                                                                value_1328 = _roots.keep(_Vector([value_1327], 1))
                                                                                local_t2p_l112_d2555c70f0_1328 = _roots.bind(_Cell(value_1328))
                                                                            value_1330 = _roots.keep(local_t2p_l112_d2555c70f0_1328)
                                                                            value_1331 = value_1330
                                                                        value_1332 = _Cell(value_1331)
                                                                        _stmt_stack[-1].append(value_1332)
                                                                        value_1333 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1313, value_1315, value_1317, value_1332)
                                                                        _stmt_stack[-1].append(value_1333)
                                                                        value_1334 = value_1333
                                                                    local_t2p_l113_2af19f2002_1334 = value_1334
                                                                    _roots.scopes[-1].append(local_t2p_l113_2af19f2002_1334)
                                                                with _roots.heap.statement_context:
                                                                    value_1336 = local_t2p_l113_2af19f2002_1334
                                                                    value_1337 = _Cell(value_1336)
                                                                    _stmt_stack[-1].append(value_1337)
                                                                    value_1338 = "join"
                                                                    value_1339 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1338,))
                                                                    _stmt_stack[-1].append(value_1339)
                                                                    value_1340 = _Cell(value_1339)
                                                                    _stmt_stack[-1].append(value_1340)
                                                                    value_1341 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1337, value_1340)
                                                                    _stmt_stack[-1].append(value_1341)
                                                                    local_t2p_l114_c1b047f1d0_1341 = value_1341
                                                                    _roots.scopes[-1].append(local_t2p_l114_c1b047f1d0_1341)
                                                                with _roots.heap.statement_context:
                                                                    value_1343 = local_t2p_l113_2af19f2002_1334
                                                                    value_1344 = _Cell(value_1343)
                                                                    _stmt_stack[-1].append(value_1344)
                                                                    value_1345 = local_t2p_l114_c1b047f1d0_1341
                                                                    value_1346 = _Cell(value_1345)
                                                                    _stmt_stack[-1].append(value_1346)
                                                                    value_1347 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1344, value_1346)
                                                                    _stmt_stack[-1].append(value_1347)
                                                                    local_t2p_l115_7d3eede67d_1347 = value_1347
                                                                    _roots.scopes[-1].append(local_t2p_l115_7d3eede67d_1347)
                                                                value_1349 = local_t2p_l115_7d3eede67d_1347
                                                                value_1350 = _Cell(value_1349)
                                                                _stmt_stack[-1].append(value_1350)
                                                                value_1351 = local_t2p_l113_2af19f2002_1334
                                                                value_1352 = _Cell(value_1351)
                                                                _stmt_stack[-1].append(value_1352)
                                                                value_1353 = local_t2p_l114_c1b047f1d0_1341
                                                                value_1354 = _Cell(value_1353)
                                                                _stmt_stack[-1].append(value_1354)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_1355 = " | "
                                                                        value_1356 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1355,))
                                                                        value_1357 = _Cell(value_1356)
                                                                        value_1358 = _Vector([value_1357], 1)
                                                                        local_t2p_l116_1b5eaeac14_1358 = _roots.bind(_Cell(value_1358))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_1360 = _roots.keep(local_t2p_l116_1b5eaeac14_1358)
                                                                    value_1361 = value_1360
                                                                value_1362 = _Cell(value_1361)
                                                                _stmt_stack[-1].append(value_1362)
                                                                value_1363 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1350, value_1352, value_1354, value_1362)
                                                                _stmt_stack[-1].append(value_1363)
                                                                value_1364 = value_1363
                                                            value_1365 = _Cell(value_1364)
                                                            _stmt_stack[-1].append(value_1365)
                                                            value_1366 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1293, value_1365)
                                                        with _roots.heap.statement_context:
                                                            value_1367 = "Valor de discriminação inválido. Esperava "
                                                            value_1368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1367,))
                                                            _stmt_stack[-1].append(value_1368)
                                                            value_1369 = _Cell(value_1368)
                                                            _stmt_stack[-1].append(value_1369)
                                                            value_1370 = local_t2p_l108_d9cd7b3475_1290
                                                            value_1371 = _Cell(value_1370)
                                                            _stmt_stack[-1].append(value_1371)
                                                            value_1372 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1371)
                                                            _stmt_stack[-1].append(value_1372)
                                                            value_1373 = _Cell(value_1372)
                                                            _stmt_stack[-1].append(value_1373)
                                                            value_1374 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1373)
                                                            _stmt_stack[-1].append(value_1374)
                                                            value_1375 = _Cell(value_1374)
                                                            _stmt_stack[-1].append(value_1375)
                                                            value_1376 = ""
                                                            value_1377 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1376,))
                                                            _stmt_stack[-1].append(value_1377)
                                                            value_1378 = _Cell(value_1377)
                                                            _stmt_stack[-1].append(value_1378)
                                                            value_1379 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1375, value_1378)
                                                            _stmt_stack[-1].append(value_1379)
                                                            value_1380 = _Cell(value_1379)
                                                            _stmt_stack[-1].append(value_1380)
                                                            value_1381 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1369, value_1380)
                                                            _stmt_stack[-1].append(value_1381)
                                                            raise _Return(value_1381)
                                                else:
                                                    pass
                                            _stmt_stack.append([])
                                            try:
                                                value_1382 = "Entrada inválida"
                                                value_1383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1382,))
                                                _stmt_stack[-1].append(value_1383)
                                                raise _Return(value_1383)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1221()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1384 = local_t2p_l49_dfa465f779_12
                                    value_1385 = value_1384 <= 9
                                    if value_1385:
                                        def value_1386():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            with _roots.heap.statement_context:
                                                value_1387 = "Entrada inválida n"
                                                value_1388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1387,))
                                                _stmt_stack[-1].append(value_1388)
                                                value_1389 = _Cell(value_1388)
                                                _stmt_stack[-1].append(value_1389)
                                                value_1390 = local_t2p_l43_afdf41e8b9_2.get()
                                                _stmt_stack[-1].append(value_1390)
                                                value_1391 = _Cell(value_1390)
                                                _stmt_stack[-1].append(value_1391)
                                                value_1392 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1391)
                                                _stmt_stack[-1].append(value_1392)
                                                value_1393 = _Cell(value_1392)
                                                _stmt_stack[-1].append(value_1393)
                                                value_1394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1394)
                                                value_1395 = _Cell(value_1394)
                                                _stmt_stack[-1].append(value_1395)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1396 = local_t2p_l47_e24738c294_6.get()
                                                        _stmt_stack[-1].append(value_1396)
                                                        value_1397 = _Cell(value_1396)
                                                        _stmt_stack[-1].append(value_1397)
                                                        value_1398 = _Cell("origin")
                                                        _stmt_stack[-1].append(value_1398)
                                                        value_1399 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1397, value_1398)
                                                        _stmt_stack[-1].append(value_1399)
                                                        value_1400 = _Cell(value_1399)
                                                        _stmt_stack[-1].append(value_1400)
                                                        value_1401 = "definite"
                                                        value_1402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1401,))
                                                        _stmt_stack[-1].append(value_1402)
                                                        value_1403 = _Cell(value_1402)
                                                        _stmt_stack[-1].append(value_1403)
                                                        value_1404 = _roots.keep(_Vector([value_1400, value_1403], 2))
                                                        local_t2p_l117_eddef7ff3e_1404 = _roots.bind(_Cell(value_1404))
                                                    value_1406 = _roots.keep(local_t2p_l117_eddef7ff3e_1404)
                                                    value_1407 = value_1406
                                                value_1408 = _Cell(value_1407)
                                                _stmt_stack[-1].append(value_1408)
                                                value_1409 = _Cell("translateOriginWithArticle")
                                                _stmt_stack[-1].append(value_1409)
                                                value_1410 = _Cell(True)
                                                _stmt_stack[-1].append(value_1410)
                                                value_1411 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1393, value_1395, value_1408, value_1409, value_1410)
                                                _stmt_stack[-1].append(value_1411)
                                                value_1412 = _Cell(value_1411)
                                                _stmt_stack[-1].append(value_1412)
                                                value_1413 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1412)
                                                _stmt_stack[-1].append(value_1413)
                                                value_1414 = _Cell(value_1413)
                                                _stmt_stack[-1].append(value_1414)
                                                value_1415 = ""
                                                value_1416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1415,))
                                                _stmt_stack[-1].append(value_1416)
                                                value_1417 = _Cell(value_1416)
                                                _stmt_stack[-1].append(value_1417)
                                                value_1418 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1414, value_1417)
                                                _stmt_stack[-1].append(value_1418)
                                                value_1419 = _Cell(value_1418)
                                                _stmt_stack[-1].append(value_1419)
                                                value_1420 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1389, value_1419)
                                                _stmt_stack[-1].append(value_1420)
                                                raise _Return(value_1420)
                                        value_1386()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1421 = local_t2p_l49_dfa465f779_12
                                    value_1422 = value_1421 <= 10
                                    if value_1422:
                                        def value_1423():
                                            nonlocal local_t2p_l49_dfa465f779_12
                                            _stmt_stack.append([])
                                            try:
                                                value_1424 = "Entrada inválida"
                                                value_1425 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1424,))
                                                _stmt_stack[-1].append(value_1425)
                                                raise _Return(value_1425)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1423()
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
                                if value_15.type_key == "_exception_fd8a64fcac9de3":
                                    with _roots.heap.scope_context:
                                        local_t2p_l118_0f6ac37989_1425 = _roots.bind(_Cell(value_15.value))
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
                value_1427 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1427)
                raise _Return(value_1427)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665(state, local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l123_b768544202_4, local_t2p_l124_90f030d837_5, local_t2p_l125_dfc203f750_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665 = True
    with state._heap.frame(state, (local_t2p_l119_ee62bc8e3f_0, local_t2p_l120_83e9545801_1, local_t2p_l121_e79894b9e9_2, local_t2p_l122_6062ad4e09_3, local_t2p_l123_b768544202_4, local_t2p_l124_90f030d837_5, local_t2p_l125_dfc203f750_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l119_ee62bc8e3f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l120_83e9545801_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l121_e79894b9e9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l125_dfc203f750_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l122_6062ad4e09_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l123_b768544202_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l125_dfc203f750_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = fn____npm_cache_packages_e149b34141797f1bdf_02102f5a69(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ac28803aa6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ac28803aa6(state, local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ac28803aa6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac28803aa6, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_a28d0c353178, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac28803aa6:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ac28803aa6 = True
    with state._heap.frame(state, (local_t2p_l126_a538c967b7_0, local_t2p_l127_ca7e0756c7_1, local_t2p_l128_3a025aedb1_2,)) as _roots:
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
                local_t2p_l129_56603719a4_6 = value_6
                _roots.scopes[-1].append(local_t2p_l129_56603719a4_6)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l129_56603719a4_6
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
                value_13 = _Cell("translateOriginWithArticle")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(True)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l130_57da4bd172_15 = value_15
                _roots.scopes[-1].append(local_t2p_l130_57da4bd172_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l130_57da4bd172_15
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_18, value_20)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_22 = _Cell("Sizable")
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(False)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                local_t2p_l131_8161343142_24 = value_24
                _roots.scopes[-1].append(local_t2p_l131_8161343142_24)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_26 = _Cell("FormatDictionary")
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(False)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                local_t2p_l132_5f21fb8a24_28 = value_28
                _roots.scopes[-1].append(local_t2p_l132_5f21fb8a24_28)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_30 = _Cell("Gender")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(False)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                local_t2p_l133_93c8fd8dd5_32 = value_32
                _roots.scopes[-1].append(local_t2p_l133_93c8fd8dd5_32)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_34 = _Cell("TypeDictionary")
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(False)
                _stmt_stack[-1].append(value_35)
                value_36 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_34, value_35)
                _stmt_stack[-1].append(value_36)
                local_t2p_l134_a802cd0be7_36 = value_36
                _roots.scopes[-1].append(local_t2p_l134_a802cd0be7_36)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_38 = local_t2p_l129_56603719a4_6
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("getSizing")
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(1.0)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell("function getSizing(origin) {\n        return Sizable[origin] ?? null;\n    }")
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell(True)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(True)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l131_8161343142_24
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                def value_47(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_48 = capture0.get()
                        value_49 = _Cell(value_48)
                        return value_47(value_49)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e03e27e56e), (state, capture0,))
                value_50 = _roots.keep(value_47(value_46))
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_40, value_41, value_42, value_43, value_44, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_39, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l130_57da4bd172_15
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("translateOriginWithArticle")
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(2.0)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("function translateOriginWithArticle(type, articleType) {\n        const translatedValue = TypeDictionary[type] ?? { name: `valor \"${type}\"`, articles: Gender.masculine };\n        return `${translatedValue.articles[articleType]} ${translatedValue.name}`;\n    }")
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(True)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = local_t2p_l133_93c8fd8dd5_32
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = local_t2p_l134_a802cd0be7_36
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                def value_66(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return fn____npm_cache_packages_e149b34141797f1bdf_978078c813(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_67 = capture0.get()
                        value_68 = _Cell(value_67)
                        value_69 = capture1.get()
                        value_70 = _Cell(value_69)
                        return value_66(value_68, value_70)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_978078c813, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_978078c813), (state, capture0, capture1,))
                value_71 = _roots.keep(value_66(value_63, value_65))
                value_72 = _Cell(value_71)
                _stmt_stack[-1].append(value_72)
                value_73 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_57, value_58, value_59, value_60, value_61, value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = _Cell(value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_56, value_74)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_76 = local_t2p_l131_8161343142_24
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_78 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_78)
                        local_t2p_l135_096085a258_78 = value_78
                        _roots.scopes[-1].append(local_t2p_l135_096085a258_78)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_80 = local_t2p_l135_096085a258_78
                        value_81 = _Cell(value_80)
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell("string")
                        _stmt_stack[-1].append(value_82)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_83 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_83)
                                local_t2p_l136_ae846fa7aa_83 = value_83
                                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_83)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_85 = local_t2p_l136_ae846fa7aa_83
                                value_86 = _Cell(value_85)
                                _stmt_stack[-1].append(value_86)
                                value_87 = _Cell("unit")
                                _stmt_stack[-1].append(value_87)
                                value_88 = "caracteres"
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_90)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_92 = local_t2p_l136_ae846fa7aa_83
                            value_93 = value_92
                        value_94 = _Cell(value_93)
                        _stmt_stack[-1].append(value_94)
                        value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_81, value_82, value_94)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_96 = local_t2p_l135_096085a258_78
                        value_97 = _Cell(value_96)
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell("file")
                        _stmt_stack[-1].append(value_98)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_99 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_99)
                                local_t2p_l137_81d478ef98_99 = value_99
                                _roots.scopes[-1].append(local_t2p_l137_81d478ef98_99)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l137_81d478ef98_99
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = _Cell("unit")
                                _stmt_stack[-1].append(value_103)
                                value_104 = "bytes"
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_102, value_103, value_106)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = local_t2p_l137_81d478ef98_99
                            value_109 = value_108
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_97, value_98, value_110)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_112 = local_t2p_l135_096085a258_78
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("array")
                        _stmt_stack[-1].append(value_114)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_115 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_115)
                                local_t2p_l138_ca7e7b6362_115 = value_115
                                _roots.scopes[-1].append(local_t2p_l138_ca7e7b6362_115)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_117 = local_t2p_l138_ca7e7b6362_115
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell("unit")
                                _stmt_stack[-1].append(value_119)
                                value_120 = "elementos"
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
                            value_124 = local_t2p_l138_ca7e7b6362_115
                            value_125 = value_124
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_113, value_114, value_126)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_128 = local_t2p_l135_096085a258_78
                        value_129 = _Cell(value_128)
                        _stmt_stack[-1].append(value_129)
                        value_130 = _Cell("set")
                        _stmt_stack[-1].append(value_130)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_131 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_131)
                                local_t2p_l139_5521bc3a57_131 = value_131
                                _roots.scopes[-1].append(local_t2p_l139_5521bc3a57_131)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_133 = local_t2p_l139_5521bc3a57_131
                                value_134 = _Cell(value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell("unit")
                                _stmt_stack[-1].append(value_135)
                                value_136 = "elementos"
                                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                _stmt_stack[-1].append(value_137)
                                value_138 = _Cell(value_137)
                                _stmt_stack[-1].append(value_138)
                                value_139 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_134, value_135, value_138)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_140 = local_t2p_l139_5521bc3a57_131
                            value_141 = value_140
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_129, value_130, value_142)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_144 = local_t2p_l135_096085a258_78
                        value_145 = _Cell(value_144)
                        _stmt_stack[-1].append(value_145)
                        value_146 = _Cell("map")
                        _stmt_stack[-1].append(value_146)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_147 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_147)
                                local_t2p_l140_e536a2cffc_147 = value_147
                                _roots.scopes[-1].append(local_t2p_l140_e536a2cffc_147)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_149 = local_t2p_l140_e536a2cffc_147
                                value_150 = _Cell(value_149)
                                _stmt_stack[-1].append(value_150)
                                value_151 = _Cell("unit")
                                _stmt_stack[-1].append(value_151)
                                value_152 = "entradas"
                                value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                _stmt_stack[-1].append(value_153)
                                value_154 = _Cell(value_153)
                                _stmt_stack[-1].append(value_154)
                                value_155 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_150, value_151, value_154)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_156 = local_t2p_l140_e536a2cffc_147
                            value_157 = value_156
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_145, value_146, value_158)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_160 = local_t2p_l135_096085a258_78
                    value_161 = value_160
                value_162 = _Cell(value_161)
                _stmt_stack[-1].append(value_162)
                value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_77, value_162)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_164 = local_t2p_l132_5f21fb8a24_28
                value_165 = _Cell(value_164)
                _stmt_stack[-1].append(value_165)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_166 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_166)
                        local_t2p_l141_870182163f_166 = value_166
                        _roots.scopes[-1].append(local_t2p_l141_870182163f_166)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_168 = local_t2p_l141_870182163f_166
                        value_169 = _Cell(value_168)
                        _stmt_stack[-1].append(value_169)
                        value_170 = _Cell("regex")
                        _stmt_stack[-1].append(value_170)
                        value_171 = "a entrada"
                        value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_171,))
                        _stmt_stack[-1].append(value_172)
                        value_173 = _Cell(value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_169, value_170, value_173)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_175 = local_t2p_l141_870182163f_166
                        value_176 = _Cell(value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell("email")
                        _stmt_stack[-1].append(value_177)
                        value_178 = "o endereço de e-mail"
                        value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_176, value_177, value_180)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_182 = local_t2p_l141_870182163f_166
                        value_183 = _Cell(value_182)
                        _stmt_stack[-1].append(value_183)
                        value_184 = _Cell("url")
                        _stmt_stack[-1].append(value_184)
                        value_185 = "o URL"
                        value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                        _stmt_stack[-1].append(value_186)
                        value_187 = _Cell(value_186)
                        _stmt_stack[-1].append(value_187)
                        value_188 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_183, value_184, value_187)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_189 = local_t2p_l141_870182163f_166
                        value_190 = _Cell(value_189)
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell("emoji")
                        _stmt_stack[-1].append(value_191)
                        value_192 = "o emoji"
                        value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                        _stmt_stack[-1].append(value_193)
                        value_194 = _Cell(value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_190, value_191, value_194)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_196 = local_t2p_l141_870182163f_166
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = _Cell("uuid")
                        _stmt_stack[-1].append(value_198)
                        value_199 = "o UUID"
                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                        _stmt_stack[-1].append(value_200)
                        value_201 = _Cell(value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_197, value_198, value_201)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_203 = local_t2p_l141_870182163f_166
                        value_204 = _Cell(value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell("uuidv4")
                        _stmt_stack[-1].append(value_205)
                        value_206 = "o UUIDv4"
                        value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_206,))
                        _stmt_stack[-1].append(value_207)
                        value_208 = _Cell(value_207)
                        _stmt_stack[-1].append(value_208)
                        value_209 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_204, value_205, value_208)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_210 = local_t2p_l141_870182163f_166
                        value_211 = _Cell(value_210)
                        _stmt_stack[-1].append(value_211)
                        value_212 = _Cell("uuidv6")
                        _stmt_stack[-1].append(value_212)
                        value_213 = "o UUIDv6"
                        value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                        _stmt_stack[-1].append(value_214)
                        value_215 = _Cell(value_214)
                        _stmt_stack[-1].append(value_215)
                        value_216 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_211, value_212, value_215)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_217 = local_t2p_l141_870182163f_166
                        value_218 = _Cell(value_217)
                        _stmt_stack[-1].append(value_218)
                        value_219 = _Cell("nanoid")
                        _stmt_stack[-1].append(value_219)
                        value_220 = "o nanoid"
                        value_221 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_220,))
                        _stmt_stack[-1].append(value_221)
                        value_222 = _Cell(value_221)
                        _stmt_stack[-1].append(value_222)
                        value_223 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_218, value_219, value_222)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_224 = local_t2p_l141_870182163f_166
                        value_225 = _Cell(value_224)
                        _stmt_stack[-1].append(value_225)
                        value_226 = _Cell("guid")
                        _stmt_stack[-1].append(value_226)
                        value_227 = "o GUID"
                        value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell(value_228)
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_225, value_226, value_229)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_231 = local_t2p_l141_870182163f_166
                        value_232 = _Cell(value_231)
                        _stmt_stack[-1].append(value_232)
                        value_233 = _Cell("cuid")
                        _stmt_stack[-1].append(value_233)
                        value_234 = "o cuid"
                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
                        _stmt_stack[-1].append(value_235)
                        value_236 = _Cell(value_235)
                        _stmt_stack[-1].append(value_236)
                        value_237 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_232, value_233, value_236)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_238 = local_t2p_l141_870182163f_166
                        value_239 = _Cell(value_238)
                        _stmt_stack[-1].append(value_239)
                        value_240 = _Cell("cuid2")
                        _stmt_stack[-1].append(value_240)
                        value_241 = "o cuid2"
                        value_242 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_241,))
                        _stmt_stack[-1].append(value_242)
                        value_243 = _Cell(value_242)
                        _stmt_stack[-1].append(value_243)
                        value_244 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_239, value_240, value_243)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_245 = local_t2p_l141_870182163f_166
                        value_246 = _Cell(value_245)
                        _stmt_stack[-1].append(value_246)
                        value_247 = _Cell("ulid")
                        _stmt_stack[-1].append(value_247)
                        value_248 = "o ULID"
                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_246, value_247, value_250)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_252 = local_t2p_l141_870182163f_166
                        value_253 = _Cell(value_252)
                        _stmt_stack[-1].append(value_253)
                        value_254 = _Cell("xid")
                        _stmt_stack[-1].append(value_254)
                        value_255 = "o XID"
                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                        _stmt_stack[-1].append(value_256)
                        value_257 = _Cell(value_256)
                        _stmt_stack[-1].append(value_257)
                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_253, value_254, value_257)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_259 = local_t2p_l141_870182163f_166
                        value_260 = _Cell(value_259)
                        _stmt_stack[-1].append(value_260)
                        value_261 = _Cell("ksuid")
                        _stmt_stack[-1].append(value_261)
                        value_262 = "o KSUID"
                        value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_262,))
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell(value_263)
                        _stmt_stack[-1].append(value_264)
                        value_265 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_260, value_261, value_264)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_266 = local_t2p_l141_870182163f_166
                        value_267 = _Cell(value_266)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell("datetime")
                        _stmt_stack[-1].append(value_268)
                        value_269 = "a data e hora ISO"
                        value_270 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_269,))
                        _stmt_stack[-1].append(value_270)
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_267, value_268, value_271)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_273 = local_t2p_l141_870182163f_166
                        value_274 = _Cell(value_273)
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell("date")
                        _stmt_stack[-1].append(value_275)
                        value_276 = "a data ISO"
                        value_277 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_276,))
                        _stmt_stack[-1].append(value_277)
                        value_278 = _Cell(value_277)
                        _stmt_stack[-1].append(value_278)
                        value_279 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_274, value_275, value_278)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_280 = local_t2p_l141_870182163f_166
                        value_281 = _Cell(value_280)
                        _stmt_stack[-1].append(value_281)
                        value_282 = _Cell("time")
                        _stmt_stack[-1].append(value_282)
                        value_283 = "a hora ISO"
                        value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
                        _stmt_stack[-1].append(value_284)
                        value_285 = _Cell(value_284)
                        _stmt_stack[-1].append(value_285)
                        value_286 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_281, value_282, value_285)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_287 = local_t2p_l141_870182163f_166
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("duration")
                        _stmt_stack[-1].append(value_289)
                        value_290 = "a duração ISO"
                        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_290,))
                        _stmt_stack[-1].append(value_291)
                        value_292 = _Cell(value_291)
                        _stmt_stack[-1].append(value_292)
                        value_293 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_288, value_289, value_292)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_294 = local_t2p_l141_870182163f_166
                        value_295 = _Cell(value_294)
                        _stmt_stack[-1].append(value_295)
                        value_296 = _Cell("ipv4")
                        _stmt_stack[-1].append(value_296)
                        value_297 = "o endereço IPv4"
                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                        _stmt_stack[-1].append(value_298)
                        value_299 = _Cell(value_298)
                        _stmt_stack[-1].append(value_299)
                        value_300 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_295, value_296, value_299)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_301 = local_t2p_l141_870182163f_166
                        value_302 = _Cell(value_301)
                        _stmt_stack[-1].append(value_302)
                        value_303 = _Cell("ipv6")
                        _stmt_stack[-1].append(value_303)
                        value_304 = "o endereço IPv6"
                        value_305 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_304,))
                        _stmt_stack[-1].append(value_305)
                        value_306 = _Cell(value_305)
                        _stmt_stack[-1].append(value_306)
                        value_307 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_302, value_303, value_306)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_308 = local_t2p_l141_870182163f_166
                        value_309 = _Cell(value_308)
                        _stmt_stack[-1].append(value_309)
                        value_310 = _Cell("mac")
                        _stmt_stack[-1].append(value_310)
                        value_311 = "o endereço MAC"
                        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                        _stmt_stack[-1].append(value_312)
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_309, value_310, value_313)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_315 = local_t2p_l141_870182163f_166
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = _Cell("cidrv4")
                        _stmt_stack[-1].append(value_317)
                        value_318 = "o intervalo de endereços IPv4"
                        value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                        _stmt_stack[-1].append(value_319)
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_316, value_317, value_320)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_322 = local_t2p_l141_870182163f_166
                        value_323 = _Cell(value_322)
                        _stmt_stack[-1].append(value_323)
                        value_324 = _Cell("cidrv6")
                        _stmt_stack[-1].append(value_324)
                        value_325 = "o intervalo de endereços IPv6"
                        value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_325,))
                        _stmt_stack[-1].append(value_326)
                        value_327 = _Cell(value_326)
                        _stmt_stack[-1].append(value_327)
                        value_328 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_323, value_324, value_327)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_329 = local_t2p_l141_870182163f_166
                        value_330 = _Cell(value_329)
                        _stmt_stack[-1].append(value_330)
                        value_331 = _Cell("base64")
                        _stmt_stack[-1].append(value_331)
                        value_332 = "o texto codificado em base64"
                        value_333 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_332,))
                        _stmt_stack[-1].append(value_333)
                        value_334 = _Cell(value_333)
                        _stmt_stack[-1].append(value_334)
                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_330, value_331, value_334)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_336 = local_t2p_l141_870182163f_166
                        value_337 = _Cell(value_336)
                        _stmt_stack[-1].append(value_337)
                        value_338 = _Cell("base64url")
                        _stmt_stack[-1].append(value_338)
                        value_339 = "o texto codificado em base64url"
                        value_340 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_339,))
                        _stmt_stack[-1].append(value_340)
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_337, value_338, value_341)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_343 = local_t2p_l141_870182163f_166
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = _Cell("json_string")
                        _stmt_stack[-1].append(value_345)
                        value_346 = "o texto JSON"
                        value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                        _stmt_stack[-1].append(value_347)
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_344, value_345, value_348)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_350 = local_t2p_l141_870182163f_166
                        value_351 = _Cell(value_350)
                        _stmt_stack[-1].append(value_351)
                        value_352 = _Cell("e164")
                        _stmt_stack[-1].append(value_352)
                        value_353 = "o número E.164"
                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
                        _stmt_stack[-1].append(value_354)
                        value_355 = _Cell(value_354)
                        _stmt_stack[-1].append(value_355)
                        value_356 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_351, value_352, value_355)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_357 = local_t2p_l141_870182163f_166
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = _Cell("credit_card")
                        _stmt_stack[-1].append(value_359)
                        value_360 = "o número de cartão de crédito"
                        value_361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_360,))
                        _stmt_stack[-1].append(value_361)
                        value_362 = _Cell(value_361)
                        _stmt_stack[-1].append(value_362)
                        value_363 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_358, value_359, value_362)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_364 = local_t2p_l141_870182163f_166
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = _Cell("currency_code")
                        _stmt_stack[-1].append(value_366)
                        value_367 = "o código de moeda"
                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                        _stmt_stack[-1].append(value_368)
                        value_369 = _Cell(value_368)
                        _stmt_stack[-1].append(value_369)
                        value_370 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_365, value_366, value_369)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_371 = local_t2p_l141_870182163f_166
                        value_372 = _Cell(value_371)
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell("iban")
                        _stmt_stack[-1].append(value_373)
                        value_374 = "o IBAN"
                        value_375 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_374,))
                        _stmt_stack[-1].append(value_375)
                        value_376 = _Cell(value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_372, value_373, value_376)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_378 = local_t2p_l141_870182163f_166
                        value_379 = _Cell(value_378)
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell("jwt")
                        _stmt_stack[-1].append(value_380)
                        value_381 = "o JWT"
                        value_382 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_381,))
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(value_382)
                        _stmt_stack[-1].append(value_383)
                        value_384 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_379, value_380, value_383)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_385 = local_t2p_l141_870182163f_166
                        value_386 = _Cell(value_385)
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell("template_literal")
                        _stmt_stack[-1].append(value_387)
                        value_388 = "a entrada"
                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_388,))
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_386, value_387, value_390)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_392 = local_t2p_l141_870182163f_166
                    value_393 = value_392
                value_394 = _Cell(value_393)
                _stmt_stack[-1].append(value_394)
                value_395 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_165, value_394)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_396 = local_t2p_l133_93c8fd8dd5_32
                value_397 = _Cell(value_396)
                _stmt_stack[-1].append(value_397)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_398 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_398)
                        local_t2p_l142_7614050236_398 = value_398
                        _roots.scopes[-1].append(local_t2p_l142_7614050236_398)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_400 = local_t2p_l142_7614050236_398
                        value_401 = _Cell(value_400)
                        _stmt_stack[-1].append(value_401)
                        value_402 = _Cell("masculine")
                        _stmt_stack[-1].append(value_402)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_403 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_403)
                                local_t2p_l143_6d81c35155_403 = value_403
                                _roots.scopes[-1].append(local_t2p_l143_6d81c35155_403)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_405 = local_t2p_l143_6d81c35155_403
                                value_406 = _Cell(value_405)
                                _stmt_stack[-1].append(value_406)
                                value_407 = _Cell("definite")
                                _stmt_stack[-1].append(value_407)
                                value_408 = "o"
                                value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_408,))
                                _stmt_stack[-1].append(value_409)
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_406, value_407, value_410)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_412 = local_t2p_l143_6d81c35155_403
                                value_413 = _Cell(value_412)
                                _stmt_stack[-1].append(value_413)
                                value_414 = _Cell("indefinite")
                                _stmt_stack[-1].append(value_414)
                                value_415 = "um"
                                value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_415,))
                                _stmt_stack[-1].append(value_416)
                                value_417 = _Cell(value_416)
                                _stmt_stack[-1].append(value_417)
                                value_418 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_413, value_414, value_417)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_419 = local_t2p_l143_6d81c35155_403
                            value_420 = value_419
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_401, value_402, value_421)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_423 = local_t2p_l142_7614050236_398
                        value_424 = _Cell(value_423)
                        _stmt_stack[-1].append(value_424)
                        value_425 = _Cell("feminine")
                        _stmt_stack[-1].append(value_425)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_426 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_426)
                                local_t2p_l144_afba9a0f90_426 = value_426
                                _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_426)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_428 = local_t2p_l144_afba9a0f90_426
                                value_429 = _Cell(value_428)
                                _stmt_stack[-1].append(value_429)
                                value_430 = _Cell("definite")
                                _stmt_stack[-1].append(value_430)
                                value_431 = "a"
                                value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                _stmt_stack[-1].append(value_432)
                                value_433 = _Cell(value_432)
                                _stmt_stack[-1].append(value_433)
                                value_434 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_429, value_430, value_433)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_435 = local_t2p_l144_afba9a0f90_426
                                value_436 = _Cell(value_435)
                                _stmt_stack[-1].append(value_436)
                                value_437 = _Cell("indefinite")
                                _stmt_stack[-1].append(value_437)
                                value_438 = "uma"
                                value_439 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_438,))
                                _stmt_stack[-1].append(value_439)
                                value_440 = _Cell(value_439)
                                _stmt_stack[-1].append(value_440)
                                value_441 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_436, value_437, value_440)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_442 = local_t2p_l144_afba9a0f90_426
                            value_443 = value_442
                        value_444 = _Cell(value_443)
                        _stmt_stack[-1].append(value_444)
                        value_445 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_424, value_425, value_444)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_446 = local_t2p_l142_7614050236_398
                    value_447 = value_446
                value_448 = _Cell(value_447)
                _stmt_stack[-1].append(value_448)
                value_449 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_397, value_448)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_450 = local_t2p_l134_a802cd0be7_36
                value_451 = _Cell(value_450)
                _stmt_stack[-1].append(value_451)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_452 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_452)
                        local_t2p_l145_0cd52f4c23_452 = value_452
                        _roots.scopes[-1].append(local_t2p_l145_0cd52f4c23_452)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_454 = local_t2p_l145_0cd52f4c23_452
                        value_455 = _Cell(value_454)
                        _stmt_stack[-1].append(value_455)
                        value_456 = _Cell("string")
                        _stmt_stack[-1].append(value_456)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_457 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_457)
                                local_t2p_l146_e0c98ecf34_457 = value_457
                                _roots.scopes[-1].append(local_t2p_l146_e0c98ecf34_457)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_459 = local_t2p_l146_e0c98ecf34_457
                                value_460 = _Cell(value_459)
                                _stmt_stack[-1].append(value_460)
                                value_461 = _Cell("name")
                                _stmt_stack[-1].append(value_461)
                                value_462 = "texto"
                                value_463 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_462,))
                                _stmt_stack[-1].append(value_463)
                                value_464 = _Cell(value_463)
                                _stmt_stack[-1].append(value_464)
                                value_465 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_460, value_461, value_464)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_466 = local_t2p_l146_e0c98ecf34_457
                                value_467 = _Cell(value_466)
                                _stmt_stack[-1].append(value_467)
                                value_468 = _Cell("articles")
                                _stmt_stack[-1].append(value_468)
                                value_469 = local_t2p_l133_93c8fd8dd5_32
                                value_470 = _Cell(value_469)
                                _stmt_stack[-1].append(value_470)
                                value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470)
                                _stmt_stack[-1].append(value_471)
                                value_472 = _Cell(value_471)
                                _stmt_stack[-1].append(value_472)
                                value_473 = _Cell("masculine")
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
                            value_477 = local_t2p_l146_e0c98ecf34_457
                            value_478 = value_477
                        value_479 = _Cell(value_478)
                        _stmt_stack[-1].append(value_479)
                        value_480 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_455, value_456, value_479)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_481 = local_t2p_l145_0cd52f4c23_452
                        value_482 = _Cell(value_481)
                        _stmt_stack[-1].append(value_482)
                        value_483 = _Cell("number")
                        _stmt_stack[-1].append(value_483)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_484 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_484)
                                local_t2p_l147_f90dc91665_484 = value_484
                                _roots.scopes[-1].append(local_t2p_l147_f90dc91665_484)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_486 = local_t2p_l147_f90dc91665_484
                                value_487 = _Cell(value_486)
                                _stmt_stack[-1].append(value_487)
                                value_488 = _Cell("name")
                                _stmt_stack[-1].append(value_488)
                                value_489 = "número"
                                value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                                _stmt_stack[-1].append(value_490)
                                value_491 = _Cell(value_490)
                                _stmt_stack[-1].append(value_491)
                                value_492 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_487, value_488, value_491)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_493 = local_t2p_l147_f90dc91665_484
                                value_494 = _Cell(value_493)
                                _stmt_stack[-1].append(value_494)
                                value_495 = _Cell("articles")
                                _stmt_stack[-1].append(value_495)
                                value_496 = local_t2p_l133_93c8fd8dd5_32
                                value_497 = _Cell(value_496)
                                _stmt_stack[-1].append(value_497)
                                value_498 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_497)
                                _stmt_stack[-1].append(value_498)
                                value_499 = _Cell(value_498)
                                _stmt_stack[-1].append(value_499)
                                value_500 = _Cell("masculine")
                                _stmt_stack[-1].append(value_500)
                                value_501 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_499, value_500)
                                _stmt_stack[-1].append(value_501)
                                value_502 = _Cell(value_501)
                                _stmt_stack[-1].append(value_502)
                                value_503 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_494, value_495, value_502)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_504 = local_t2p_l147_f90dc91665_484
                            value_505 = value_504
                        value_506 = _Cell(value_505)
                        _stmt_stack[-1].append(value_506)
                        value_507 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_482, value_483, value_506)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_508 = local_t2p_l145_0cd52f4c23_452
                        value_509 = _Cell(value_508)
                        _stmt_stack[-1].append(value_509)
                        value_510 = _Cell("int")
                        _stmt_stack[-1].append(value_510)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_511 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_511)
                                local_t2p_l148_6d4368a803_511 = value_511
                                _roots.scopes[-1].append(local_t2p_l148_6d4368a803_511)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_513 = local_t2p_l148_6d4368a803_511
                                value_514 = _Cell(value_513)
                                _stmt_stack[-1].append(value_514)
                                value_515 = _Cell("name")
                                _stmt_stack[-1].append(value_515)
                                value_516 = "número inteiro"
                                value_517 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_516,))
                                _stmt_stack[-1].append(value_517)
                                value_518 = _Cell(value_517)
                                _stmt_stack[-1].append(value_518)
                                value_519 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_514, value_515, value_518)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_520 = local_t2p_l148_6d4368a803_511
                                value_521 = _Cell(value_520)
                                _stmt_stack[-1].append(value_521)
                                value_522 = _Cell("articles")
                                _stmt_stack[-1].append(value_522)
                                value_523 = local_t2p_l133_93c8fd8dd5_32
                                value_524 = _Cell(value_523)
                                _stmt_stack[-1].append(value_524)
                                value_525 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_524)
                                _stmt_stack[-1].append(value_525)
                                value_526 = _Cell(value_525)
                                _stmt_stack[-1].append(value_526)
                                value_527 = _Cell("masculine")
                                _stmt_stack[-1].append(value_527)
                                value_528 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_526, value_527)
                                _stmt_stack[-1].append(value_528)
                                value_529 = _Cell(value_528)
                                _stmt_stack[-1].append(value_529)
                                value_530 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_521, value_522, value_529)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_531 = local_t2p_l148_6d4368a803_511
                            value_532 = value_531
                        value_533 = _Cell(value_532)
                        _stmt_stack[-1].append(value_533)
                        value_534 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_509, value_510, value_533)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_535 = local_t2p_l145_0cd52f4c23_452
                        value_536 = _Cell(value_535)
                        _stmt_stack[-1].append(value_536)
                        value_537 = _Cell("boolean")
                        _stmt_stack[-1].append(value_537)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_538 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_538)
                                local_t2p_l149_a3697c3e83_538 = value_538
                                _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_538)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_540 = local_t2p_l149_a3697c3e83_538
                                value_541 = _Cell(value_540)
                                _stmt_stack[-1].append(value_541)
                                value_542 = _Cell("name")
                                _stmt_stack[-1].append(value_542)
                                value_543 = "valor booleano"
                                value_544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_543,))
                                _stmt_stack[-1].append(value_544)
                                value_545 = _Cell(value_544)
                                _stmt_stack[-1].append(value_545)
                                value_546 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_541, value_542, value_545)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_547 = local_t2p_l149_a3697c3e83_538
                                value_548 = _Cell(value_547)
                                _stmt_stack[-1].append(value_548)
                                value_549 = _Cell("articles")
                                _stmt_stack[-1].append(value_549)
                                value_550 = local_t2p_l133_93c8fd8dd5_32
                                value_551 = _Cell(value_550)
                                _stmt_stack[-1].append(value_551)
                                value_552 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_551)
                                _stmt_stack[-1].append(value_552)
                                value_553 = _Cell(value_552)
                                _stmt_stack[-1].append(value_553)
                                value_554 = _Cell("masculine")
                                _stmt_stack[-1].append(value_554)
                                value_555 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_553, value_554)
                                _stmt_stack[-1].append(value_555)
                                value_556 = _Cell(value_555)
                                _stmt_stack[-1].append(value_556)
                                value_557 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_548, value_549, value_556)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_558 = local_t2p_l149_a3697c3e83_538
                            value_559 = value_558
                        value_560 = _Cell(value_559)
                        _stmt_stack[-1].append(value_560)
                        value_561 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_536, value_537, value_560)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_562 = local_t2p_l145_0cd52f4c23_452
                        value_563 = _Cell(value_562)
                        _stmt_stack[-1].append(value_563)
                        value_564 = _Cell("bigint")
                        _stmt_stack[-1].append(value_564)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_565 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_565)
                                local_t2p_l150_e87f8ce08f_565 = value_565
                                _roots.scopes[-1].append(local_t2p_l150_e87f8ce08f_565)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_567 = local_t2p_l150_e87f8ce08f_565
                                value_568 = _Cell(value_567)
                                _stmt_stack[-1].append(value_568)
                                value_569 = _Cell("name")
                                _stmt_stack[-1].append(value_569)
                                value_570 = "número bigint"
                                value_571 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_570,))
                                _stmt_stack[-1].append(value_571)
                                value_572 = _Cell(value_571)
                                _stmt_stack[-1].append(value_572)
                                value_573 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_568, value_569, value_572)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_574 = local_t2p_l150_e87f8ce08f_565
                                value_575 = _Cell(value_574)
                                _stmt_stack[-1].append(value_575)
                                value_576 = _Cell("articles")
                                _stmt_stack[-1].append(value_576)
                                value_577 = local_t2p_l133_93c8fd8dd5_32
                                value_578 = _Cell(value_577)
                                _stmt_stack[-1].append(value_578)
                                value_579 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_578)
                                _stmt_stack[-1].append(value_579)
                                value_580 = _Cell(value_579)
                                _stmt_stack[-1].append(value_580)
                                value_581 = _Cell("masculine")
                                _stmt_stack[-1].append(value_581)
                                value_582 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_580, value_581)
                                _stmt_stack[-1].append(value_582)
                                value_583 = _Cell(value_582)
                                _stmt_stack[-1].append(value_583)
                                value_584 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_575, value_576, value_583)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_585 = local_t2p_l150_e87f8ce08f_565
                            value_586 = value_585
                        value_587 = _Cell(value_586)
                        _stmt_stack[-1].append(value_587)
                        value_588 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_563, value_564, value_587)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_589 = local_t2p_l145_0cd52f4c23_452
                        value_590 = _Cell(value_589)
                        _stmt_stack[-1].append(value_590)
                        value_591 = _Cell("symbol")
                        _stmt_stack[-1].append(value_591)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_592 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_592)
                                local_t2p_l151_9fc4f6207a_592 = value_592
                                _roots.scopes[-1].append(local_t2p_l151_9fc4f6207a_592)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_594 = local_t2p_l151_9fc4f6207a_592
                                value_595 = _Cell(value_594)
                                _stmt_stack[-1].append(value_595)
                                value_596 = _Cell("name")
                                _stmt_stack[-1].append(value_596)
                                value_597 = "símbolo"
                                value_598 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_597,))
                                _stmt_stack[-1].append(value_598)
                                value_599 = _Cell(value_598)
                                _stmt_stack[-1].append(value_599)
                                value_600 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_595, value_596, value_599)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_601 = local_t2p_l151_9fc4f6207a_592
                                value_602 = _Cell(value_601)
                                _stmt_stack[-1].append(value_602)
                                value_603 = _Cell("articles")
                                _stmt_stack[-1].append(value_603)
                                value_604 = local_t2p_l133_93c8fd8dd5_32
                                value_605 = _Cell(value_604)
                                _stmt_stack[-1].append(value_605)
                                value_606 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_605)
                                _stmt_stack[-1].append(value_606)
                                value_607 = _Cell(value_606)
                                _stmt_stack[-1].append(value_607)
                                value_608 = _Cell("masculine")
                                _stmt_stack[-1].append(value_608)
                                value_609 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_607, value_608)
                                _stmt_stack[-1].append(value_609)
                                value_610 = _Cell(value_609)
                                _stmt_stack[-1].append(value_610)
                                value_611 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_602, value_603, value_610)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_612 = local_t2p_l151_9fc4f6207a_592
                            value_613 = value_612
                        value_614 = _Cell(value_613)
                        _stmt_stack[-1].append(value_614)
                        value_615 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_590, value_591, value_614)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_616 = local_t2p_l145_0cd52f4c23_452
                        value_617 = _Cell(value_616)
                        _stmt_stack[-1].append(value_617)
                        value_618 = _Cell("undefined")
                        _stmt_stack[-1].append(value_618)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_619 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_619)
                                local_t2p_l152_3241db987f_619 = value_619
                                _roots.scopes[-1].append(local_t2p_l152_3241db987f_619)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_621 = local_t2p_l152_3241db987f_619
                                value_622 = _Cell(value_621)
                                _stmt_stack[-1].append(value_622)
                                value_623 = _Cell("name")
                                _stmt_stack[-1].append(value_623)
                                value_624 = "valor \"undefined\""
                                value_625 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_624,))
                                _stmt_stack[-1].append(value_625)
                                value_626 = _Cell(value_625)
                                _stmt_stack[-1].append(value_626)
                                value_627 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_622, value_623, value_626)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_628 = local_t2p_l152_3241db987f_619
                                value_629 = _Cell(value_628)
                                _stmt_stack[-1].append(value_629)
                                value_630 = _Cell("articles")
                                _stmt_stack[-1].append(value_630)
                                value_631 = local_t2p_l133_93c8fd8dd5_32
                                value_632 = _Cell(value_631)
                                _stmt_stack[-1].append(value_632)
                                value_633 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_632)
                                _stmt_stack[-1].append(value_633)
                                value_634 = _Cell(value_633)
                                _stmt_stack[-1].append(value_634)
                                value_635 = _Cell("masculine")
                                _stmt_stack[-1].append(value_635)
                                value_636 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_634, value_635)
                                _stmt_stack[-1].append(value_636)
                                value_637 = _Cell(value_636)
                                _stmt_stack[-1].append(value_637)
                                value_638 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_629, value_630, value_637)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_639 = local_t2p_l152_3241db987f_619
                            value_640 = value_639
                        value_641 = _Cell(value_640)
                        _stmt_stack[-1].append(value_641)
                        value_642 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_617, value_618, value_641)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_643 = local_t2p_l145_0cd52f4c23_452
                        value_644 = _Cell(value_643)
                        _stmt_stack[-1].append(value_644)
                        value_645 = _Cell("null")
                        _stmt_stack[-1].append(value_645)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_646 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_646)
                                local_t2p_l153_32630c5be0_646 = value_646
                                _roots.scopes[-1].append(local_t2p_l153_32630c5be0_646)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_648 = local_t2p_l153_32630c5be0_646
                                value_649 = _Cell(value_648)
                                _stmt_stack[-1].append(value_649)
                                value_650 = _Cell("name")
                                _stmt_stack[-1].append(value_650)
                                value_651 = "valor \"nulo\""
                                value_652 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_651,))
                                _stmt_stack[-1].append(value_652)
                                value_653 = _Cell(value_652)
                                _stmt_stack[-1].append(value_653)
                                value_654 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_649, value_650, value_653)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_655 = local_t2p_l153_32630c5be0_646
                                value_656 = _Cell(value_655)
                                _stmt_stack[-1].append(value_656)
                                value_657 = _Cell("articles")
                                _stmt_stack[-1].append(value_657)
                                value_658 = local_t2p_l133_93c8fd8dd5_32
                                value_659 = _Cell(value_658)
                                _stmt_stack[-1].append(value_659)
                                value_660 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_659)
                                _stmt_stack[-1].append(value_660)
                                value_661 = _Cell(value_660)
                                _stmt_stack[-1].append(value_661)
                                value_662 = _Cell("masculine")
                                _stmt_stack[-1].append(value_662)
                                value_663 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_661, value_662)
                                _stmt_stack[-1].append(value_663)
                                value_664 = _Cell(value_663)
                                _stmt_stack[-1].append(value_664)
                                value_665 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_656, value_657, value_664)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_666 = local_t2p_l153_32630c5be0_646
                            value_667 = value_666
                        value_668 = _Cell(value_667)
                        _stmt_stack[-1].append(value_668)
                        value_669 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_644, value_645, value_668)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_670 = local_t2p_l145_0cd52f4c23_452
                        value_671 = _Cell(value_670)
                        _stmt_stack[-1].append(value_671)
                        value_672 = _Cell("never")
                        _stmt_stack[-1].append(value_672)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_673 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_673)
                                local_t2p_l154_d6377fcd0c_673 = value_673
                                _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_673)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_675 = local_t2p_l154_d6377fcd0c_673
                                value_676 = _Cell(value_675)
                                _stmt_stack[-1].append(value_676)
                                value_677 = _Cell("name")
                                _stmt_stack[-1].append(value_677)
                                value_678 = "valor \"never\""
                                value_679 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_678,))
                                _stmt_stack[-1].append(value_679)
                                value_680 = _Cell(value_679)
                                _stmt_stack[-1].append(value_680)
                                value_681 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_676, value_677, value_680)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_682 = local_t2p_l154_d6377fcd0c_673
                                value_683 = _Cell(value_682)
                                _stmt_stack[-1].append(value_683)
                                value_684 = _Cell("articles")
                                _stmt_stack[-1].append(value_684)
                                value_685 = local_t2p_l133_93c8fd8dd5_32
                                value_686 = _Cell(value_685)
                                _stmt_stack[-1].append(value_686)
                                value_687 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_686)
                                _stmt_stack[-1].append(value_687)
                                value_688 = _Cell(value_687)
                                _stmt_stack[-1].append(value_688)
                                value_689 = _Cell("masculine")
                                _stmt_stack[-1].append(value_689)
                                value_690 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_688, value_689)
                                _stmt_stack[-1].append(value_690)
                                value_691 = _Cell(value_690)
                                _stmt_stack[-1].append(value_691)
                                value_692 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_683, value_684, value_691)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_693 = local_t2p_l154_d6377fcd0c_673
                            value_694 = value_693
                        value_695 = _Cell(value_694)
                        _stmt_stack[-1].append(value_695)
                        value_696 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_671, value_672, value_695)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_697 = local_t2p_l145_0cd52f4c23_452
                        value_698 = _Cell(value_697)
                        _stmt_stack[-1].append(value_698)
                        value_699 = _Cell("void")
                        _stmt_stack[-1].append(value_699)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_700 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_700)
                                local_t2p_l155_a896252f35_700 = value_700
                                _roots.scopes[-1].append(local_t2p_l155_a896252f35_700)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_702 = local_t2p_l155_a896252f35_700
                                value_703 = _Cell(value_702)
                                _stmt_stack[-1].append(value_703)
                                value_704 = _Cell("name")
                                _stmt_stack[-1].append(value_704)
                                value_705 = "valor \"void\""
                                value_706 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_705,))
                                _stmt_stack[-1].append(value_706)
                                value_707 = _Cell(value_706)
                                _stmt_stack[-1].append(value_707)
                                value_708 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_703, value_704, value_707)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_709 = local_t2p_l155_a896252f35_700
                                value_710 = _Cell(value_709)
                                _stmt_stack[-1].append(value_710)
                                value_711 = _Cell("articles")
                                _stmt_stack[-1].append(value_711)
                                value_712 = local_t2p_l133_93c8fd8dd5_32
                                value_713 = _Cell(value_712)
                                _stmt_stack[-1].append(value_713)
                                value_714 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_713)
                                _stmt_stack[-1].append(value_714)
                                value_715 = _Cell(value_714)
                                _stmt_stack[-1].append(value_715)
                                value_716 = _Cell("masculine")
                                _stmt_stack[-1].append(value_716)
                                value_717 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_715, value_716)
                                _stmt_stack[-1].append(value_717)
                                value_718 = _Cell(value_717)
                                _stmt_stack[-1].append(value_718)
                                value_719 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_710, value_711, value_718)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_720 = local_t2p_l155_a896252f35_700
                            value_721 = value_720
                        value_722 = _Cell(value_721)
                        _stmt_stack[-1].append(value_722)
                        value_723 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_698, value_699, value_722)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_724 = local_t2p_l145_0cd52f4c23_452
                        value_725 = _Cell(value_724)
                        _stmt_stack[-1].append(value_725)
                        value_726 = _Cell("date")
                        _stmt_stack[-1].append(value_726)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_727 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_727)
                                local_t2p_l156_cfe87aebb9_727 = value_727
                                _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_727)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_729 = local_t2p_l156_cfe87aebb9_727
                                value_730 = _Cell(value_729)
                                _stmt_stack[-1].append(value_730)
                                value_731 = _Cell("name")
                                _stmt_stack[-1].append(value_731)
                                value_732 = "data"
                                value_733 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_732,))
                                _stmt_stack[-1].append(value_733)
                                value_734 = _Cell(value_733)
                                _stmt_stack[-1].append(value_734)
                                value_735 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_730, value_731, value_734)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_736 = local_t2p_l156_cfe87aebb9_727
                                value_737 = _Cell(value_736)
                                _stmt_stack[-1].append(value_737)
                                value_738 = _Cell("articles")
                                _stmt_stack[-1].append(value_738)
                                value_739 = local_t2p_l133_93c8fd8dd5_32
                                value_740 = _Cell(value_739)
                                _stmt_stack[-1].append(value_740)
                                value_741 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_740)
                                _stmt_stack[-1].append(value_741)
                                value_742 = _Cell(value_741)
                                _stmt_stack[-1].append(value_742)
                                value_743 = _Cell("feminine")
                                _stmt_stack[-1].append(value_743)
                                value_744 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_742, value_743)
                                _stmt_stack[-1].append(value_744)
                                value_745 = _Cell(value_744)
                                _stmt_stack[-1].append(value_745)
                                value_746 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_737, value_738, value_745)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_747 = local_t2p_l156_cfe87aebb9_727
                            value_748 = value_747
                        value_749 = _Cell(value_748)
                        _stmt_stack[-1].append(value_749)
                        value_750 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_725, value_726, value_749)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_751 = local_t2p_l145_0cd52f4c23_452
                        value_752 = _Cell(value_751)
                        _stmt_stack[-1].append(value_752)
                        value_753 = _Cell("array")
                        _stmt_stack[-1].append(value_753)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_754 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_754)
                                local_t2p_l157_50fb04dc1b_754 = value_754
                                _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_754)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_756 = local_t2p_l157_50fb04dc1b_754
                                value_757 = _Cell(value_756)
                                _stmt_stack[-1].append(value_757)
                                value_758 = _Cell("name")
                                _stmt_stack[-1].append(value_758)
                                value_759 = "vetor"
                                value_760 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_759,))
                                _stmt_stack[-1].append(value_760)
                                value_761 = _Cell(value_760)
                                _stmt_stack[-1].append(value_761)
                                value_762 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_757, value_758, value_761)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_763 = local_t2p_l157_50fb04dc1b_754
                                value_764 = _Cell(value_763)
                                _stmt_stack[-1].append(value_764)
                                value_765 = _Cell("articles")
                                _stmt_stack[-1].append(value_765)
                                value_766 = local_t2p_l133_93c8fd8dd5_32
                                value_767 = _Cell(value_766)
                                _stmt_stack[-1].append(value_767)
                                value_768 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_767)
                                _stmt_stack[-1].append(value_768)
                                value_769 = _Cell(value_768)
                                _stmt_stack[-1].append(value_769)
                                value_770 = _Cell("masculine")
                                _stmt_stack[-1].append(value_770)
                                value_771 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_769, value_770)
                                _stmt_stack[-1].append(value_771)
                                value_772 = _Cell(value_771)
                                _stmt_stack[-1].append(value_772)
                                value_773 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_764, value_765, value_772)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_774 = local_t2p_l157_50fb04dc1b_754
                            value_775 = value_774
                        value_776 = _Cell(value_775)
                        _stmt_stack[-1].append(value_776)
                        value_777 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_752, value_753, value_776)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_778 = local_t2p_l145_0cd52f4c23_452
                        value_779 = _Cell(value_778)
                        _stmt_stack[-1].append(value_779)
                        value_780 = _Cell("object")
                        _stmt_stack[-1].append(value_780)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_781 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_781)
                                local_t2p_l158_d72a5b5a82_781 = value_781
                                _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_781)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_783 = local_t2p_l158_d72a5b5a82_781
                                value_784 = _Cell(value_783)
                                _stmt_stack[-1].append(value_784)
                                value_785 = _Cell("name")
                                _stmt_stack[-1].append(value_785)
                                value_786 = "objeto"
                                value_787 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_786,))
                                _stmt_stack[-1].append(value_787)
                                value_788 = _Cell(value_787)
                                _stmt_stack[-1].append(value_788)
                                value_789 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_784, value_785, value_788)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_790 = local_t2p_l158_d72a5b5a82_781
                                value_791 = _Cell(value_790)
                                _stmt_stack[-1].append(value_791)
                                value_792 = _Cell("articles")
                                _stmt_stack[-1].append(value_792)
                                value_793 = local_t2p_l133_93c8fd8dd5_32
                                value_794 = _Cell(value_793)
                                _stmt_stack[-1].append(value_794)
                                value_795 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_794)
                                _stmt_stack[-1].append(value_795)
                                value_796 = _Cell(value_795)
                                _stmt_stack[-1].append(value_796)
                                value_797 = _Cell("masculine")
                                _stmt_stack[-1].append(value_797)
                                value_798 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_796, value_797)
                                _stmt_stack[-1].append(value_798)
                                value_799 = _Cell(value_798)
                                _stmt_stack[-1].append(value_799)
                                value_800 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_791, value_792, value_799)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_801 = local_t2p_l158_d72a5b5a82_781
                            value_802 = value_801
                        value_803 = _Cell(value_802)
                        _stmt_stack[-1].append(value_803)
                        value_804 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_779, value_780, value_803)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_805 = local_t2p_l145_0cd52f4c23_452
                        value_806 = _Cell(value_805)
                        _stmt_stack[-1].append(value_806)
                        value_807 = _Cell("tuple")
                        _stmt_stack[-1].append(value_807)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_808 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_808)
                                local_t2p_l159_6525af1b89_808 = value_808
                                _roots.scopes[-1].append(local_t2p_l159_6525af1b89_808)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_810 = local_t2p_l159_6525af1b89_808
                                value_811 = _Cell(value_810)
                                _stmt_stack[-1].append(value_811)
                                value_812 = _Cell("name")
                                _stmt_stack[-1].append(value_812)
                                value_813 = "tuplo"
                                value_814 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_813,))
                                _stmt_stack[-1].append(value_814)
                                value_815 = _Cell(value_814)
                                _stmt_stack[-1].append(value_815)
                                value_816 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_811, value_812, value_815)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_817 = local_t2p_l159_6525af1b89_808
                                value_818 = _Cell(value_817)
                                _stmt_stack[-1].append(value_818)
                                value_819 = _Cell("articles")
                                _stmt_stack[-1].append(value_819)
                                value_820 = local_t2p_l133_93c8fd8dd5_32
                                value_821 = _Cell(value_820)
                                _stmt_stack[-1].append(value_821)
                                value_822 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_821)
                                _stmt_stack[-1].append(value_822)
                                value_823 = _Cell(value_822)
                                _stmt_stack[-1].append(value_823)
                                value_824 = _Cell("masculine")
                                _stmt_stack[-1].append(value_824)
                                value_825 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_823, value_824)
                                _stmt_stack[-1].append(value_825)
                                value_826 = _Cell(value_825)
                                _stmt_stack[-1].append(value_826)
                                value_827 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_818, value_819, value_826)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_828 = local_t2p_l159_6525af1b89_808
                            value_829 = value_828
                        value_830 = _Cell(value_829)
                        _stmt_stack[-1].append(value_830)
                        value_831 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_806, value_807, value_830)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_832 = local_t2p_l145_0cd52f4c23_452
                        value_833 = _Cell(value_832)
                        _stmt_stack[-1].append(value_833)
                        value_834 = _Cell("record")
                        _stmt_stack[-1].append(value_834)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_835 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_835)
                                local_t2p_l160_dba3228c45_835 = value_835
                                _roots.scopes[-1].append(local_t2p_l160_dba3228c45_835)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_837 = local_t2p_l160_dba3228c45_835
                                value_838 = _Cell(value_837)
                                _stmt_stack[-1].append(value_838)
                                value_839 = _Cell("name")
                                _stmt_stack[-1].append(value_839)
                                value_840 = "registo"
                                value_841 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_840,))
                                _stmt_stack[-1].append(value_841)
                                value_842 = _Cell(value_841)
                                _stmt_stack[-1].append(value_842)
                                value_843 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_838, value_839, value_842)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_844 = local_t2p_l160_dba3228c45_835
                                value_845 = _Cell(value_844)
                                _stmt_stack[-1].append(value_845)
                                value_846 = _Cell("articles")
                                _stmt_stack[-1].append(value_846)
                                value_847 = local_t2p_l133_93c8fd8dd5_32
                                value_848 = _Cell(value_847)
                                _stmt_stack[-1].append(value_848)
                                value_849 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_848)
                                _stmt_stack[-1].append(value_849)
                                value_850 = _Cell(value_849)
                                _stmt_stack[-1].append(value_850)
                                value_851 = _Cell("masculine")
                                _stmt_stack[-1].append(value_851)
                                value_852 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_850, value_851)
                                _stmt_stack[-1].append(value_852)
                                value_853 = _Cell(value_852)
                                _stmt_stack[-1].append(value_853)
                                value_854 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_845, value_846, value_853)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_855 = local_t2p_l160_dba3228c45_835
                            value_856 = value_855
                        value_857 = _Cell(value_856)
                        _stmt_stack[-1].append(value_857)
                        value_858 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_833, value_834, value_857)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_859 = local_t2p_l145_0cd52f4c23_452
                        value_860 = _Cell(value_859)
                        _stmt_stack[-1].append(value_860)
                        value_861 = _Cell("map")
                        _stmt_stack[-1].append(value_861)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_862 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_862)
                                local_t2p_l161_56399994a4_862 = value_862
                                _roots.scopes[-1].append(local_t2p_l161_56399994a4_862)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_864 = local_t2p_l161_56399994a4_862
                                value_865 = _Cell(value_864)
                                _stmt_stack[-1].append(value_865)
                                value_866 = _Cell("name")
                                _stmt_stack[-1].append(value_866)
                                value_867 = "mapa"
                                value_868 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_867,))
                                _stmt_stack[-1].append(value_868)
                                value_869 = _Cell(value_868)
                                _stmt_stack[-1].append(value_869)
                                value_870 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_865, value_866, value_869)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_871 = local_t2p_l161_56399994a4_862
                                value_872 = _Cell(value_871)
                                _stmt_stack[-1].append(value_872)
                                value_873 = _Cell("articles")
                                _stmt_stack[-1].append(value_873)
                                value_874 = local_t2p_l133_93c8fd8dd5_32
                                value_875 = _Cell(value_874)
                                _stmt_stack[-1].append(value_875)
                                value_876 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_875)
                                _stmt_stack[-1].append(value_876)
                                value_877 = _Cell(value_876)
                                _stmt_stack[-1].append(value_877)
                                value_878 = _Cell("masculine")
                                _stmt_stack[-1].append(value_878)
                                value_879 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_877, value_878)
                                _stmt_stack[-1].append(value_879)
                                value_880 = _Cell(value_879)
                                _stmt_stack[-1].append(value_880)
                                value_881 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_872, value_873, value_880)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_882 = local_t2p_l161_56399994a4_862
                            value_883 = value_882
                        value_884 = _Cell(value_883)
                        _stmt_stack[-1].append(value_884)
                        value_885 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_860, value_861, value_884)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_886 = local_t2p_l145_0cd52f4c23_452
                        value_887 = _Cell(value_886)
                        _stmt_stack[-1].append(value_887)
                        value_888 = _Cell("set")
                        _stmt_stack[-1].append(value_888)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_889 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_889)
                                local_t2p_l162_8080691cd2_889 = value_889
                                _roots.scopes[-1].append(local_t2p_l162_8080691cd2_889)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_891 = local_t2p_l162_8080691cd2_889
                                value_892 = _Cell(value_891)
                                _stmt_stack[-1].append(value_892)
                                value_893 = _Cell("name")
                                _stmt_stack[-1].append(value_893)
                                value_894 = "conjunto"
                                value_895 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_894,))
                                _stmt_stack[-1].append(value_895)
                                value_896 = _Cell(value_895)
                                _stmt_stack[-1].append(value_896)
                                value_897 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_892, value_893, value_896)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_898 = local_t2p_l162_8080691cd2_889
                                value_899 = _Cell(value_898)
                                _stmt_stack[-1].append(value_899)
                                value_900 = _Cell("articles")
                                _stmt_stack[-1].append(value_900)
                                value_901 = local_t2p_l133_93c8fd8dd5_32
                                value_902 = _Cell(value_901)
                                _stmt_stack[-1].append(value_902)
                                value_903 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_902)
                                _stmt_stack[-1].append(value_903)
                                value_904 = _Cell(value_903)
                                _stmt_stack[-1].append(value_904)
                                value_905 = _Cell("masculine")
                                _stmt_stack[-1].append(value_905)
                                value_906 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_904, value_905)
                                _stmt_stack[-1].append(value_906)
                                value_907 = _Cell(value_906)
                                _stmt_stack[-1].append(value_907)
                                value_908 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_899, value_900, value_907)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_909 = local_t2p_l162_8080691cd2_889
                            value_910 = value_909
                        value_911 = _Cell(value_910)
                        _stmt_stack[-1].append(value_911)
                        value_912 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_887, value_888, value_911)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_913 = local_t2p_l145_0cd52f4c23_452
                        value_914 = _Cell(value_913)
                        _stmt_stack[-1].append(value_914)
                        value_915 = _Cell("file")
                        _stmt_stack[-1].append(value_915)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_916 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_916)
                                local_t2p_l163_2b47db7f96_916 = value_916
                                _roots.scopes[-1].append(local_t2p_l163_2b47db7f96_916)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_918 = local_t2p_l163_2b47db7f96_916
                                value_919 = _Cell(value_918)
                                _stmt_stack[-1].append(value_919)
                                value_920 = _Cell("name")
                                _stmt_stack[-1].append(value_920)
                                value_921 = "ficheiro"
                                value_922 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_921,))
                                _stmt_stack[-1].append(value_922)
                                value_923 = _Cell(value_922)
                                _stmt_stack[-1].append(value_923)
                                value_924 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_919, value_920, value_923)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_925 = local_t2p_l163_2b47db7f96_916
                                value_926 = _Cell(value_925)
                                _stmt_stack[-1].append(value_926)
                                value_927 = _Cell("articles")
                                _stmt_stack[-1].append(value_927)
                                value_928 = local_t2p_l133_93c8fd8dd5_32
                                value_929 = _Cell(value_928)
                                _stmt_stack[-1].append(value_929)
                                value_930 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_929)
                                _stmt_stack[-1].append(value_930)
                                value_931 = _Cell(value_930)
                                _stmt_stack[-1].append(value_931)
                                value_932 = _Cell("masculine")
                                _stmt_stack[-1].append(value_932)
                                value_933 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_931, value_932)
                                _stmt_stack[-1].append(value_933)
                                value_934 = _Cell(value_933)
                                _stmt_stack[-1].append(value_934)
                                value_935 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_926, value_927, value_934)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_936 = local_t2p_l163_2b47db7f96_916
                            value_937 = value_936
                        value_938 = _Cell(value_937)
                        _stmt_stack[-1].append(value_938)
                        value_939 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_914, value_915, value_938)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_940 = local_t2p_l145_0cd52f4c23_452
                        value_941 = _Cell(value_940)
                        _stmt_stack[-1].append(value_941)
                        value_942 = _Cell("nonoptional")
                        _stmt_stack[-1].append(value_942)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_943 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_943)
                                local_t2p_l164_eedf7b2887_943 = value_943
                                _roots.scopes[-1].append(local_t2p_l164_eedf7b2887_943)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_945 = local_t2p_l164_eedf7b2887_943
                                value_946 = _Cell(value_945)
                                _stmt_stack[-1].append(value_946)
                                value_947 = _Cell("name")
                                _stmt_stack[-1].append(value_947)
                                value_948 = "valor não opcional"
                                value_949 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_948,))
                                _stmt_stack[-1].append(value_949)
                                value_950 = _Cell(value_949)
                                _stmt_stack[-1].append(value_950)
                                value_951 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_946, value_947, value_950)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_952 = local_t2p_l164_eedf7b2887_943
                                value_953 = _Cell(value_952)
                                _stmt_stack[-1].append(value_953)
                                value_954 = _Cell("articles")
                                _stmt_stack[-1].append(value_954)
                                value_955 = local_t2p_l133_93c8fd8dd5_32
                                value_956 = _Cell(value_955)
                                _stmt_stack[-1].append(value_956)
                                value_957 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_956)
                                _stmt_stack[-1].append(value_957)
                                value_958 = _Cell(value_957)
                                _stmt_stack[-1].append(value_958)
                                value_959 = _Cell("masculine")
                                _stmt_stack[-1].append(value_959)
                                value_960 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_958, value_959)
                                _stmt_stack[-1].append(value_960)
                                value_961 = _Cell(value_960)
                                _stmt_stack[-1].append(value_961)
                                value_962 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_953, value_954, value_961)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_963 = local_t2p_l164_eedf7b2887_943
                            value_964 = value_963
                        value_965 = _Cell(value_964)
                        _stmt_stack[-1].append(value_965)
                        value_966 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_941, value_942, value_965)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_967 = local_t2p_l145_0cd52f4c23_452
                        value_968 = _Cell(value_967)
                        _stmt_stack[-1].append(value_968)
                        value_969 = _Cell("nan")
                        _stmt_stack[-1].append(value_969)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_970 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_970)
                                local_t2p_l165_e9f40e69ab_970 = value_970
                                _roots.scopes[-1].append(local_t2p_l165_e9f40e69ab_970)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_972 = local_t2p_l165_e9f40e69ab_970
                                value_973 = _Cell(value_972)
                                _stmt_stack[-1].append(value_973)
                                value_974 = _Cell("name")
                                _stmt_stack[-1].append(value_974)
                                value_975 = "valor \"NaN\""
                                value_976 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_975,))
                                _stmt_stack[-1].append(value_976)
                                value_977 = _Cell(value_976)
                                _stmt_stack[-1].append(value_977)
                                value_978 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_973, value_974, value_977)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_979 = local_t2p_l165_e9f40e69ab_970
                                value_980 = _Cell(value_979)
                                _stmt_stack[-1].append(value_980)
                                value_981 = _Cell("articles")
                                _stmt_stack[-1].append(value_981)
                                value_982 = local_t2p_l133_93c8fd8dd5_32
                                value_983 = _Cell(value_982)
                                _stmt_stack[-1].append(value_983)
                                value_984 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_983)
                                _stmt_stack[-1].append(value_984)
                                value_985 = _Cell(value_984)
                                _stmt_stack[-1].append(value_985)
                                value_986 = _Cell("masculine")
                                _stmt_stack[-1].append(value_986)
                                value_987 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_985, value_986)
                                _stmt_stack[-1].append(value_987)
                                value_988 = _Cell(value_987)
                                _stmt_stack[-1].append(value_988)
                                value_989 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_980, value_981, value_988)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_990 = local_t2p_l165_e9f40e69ab_970
                            value_991 = value_990
                        value_992 = _Cell(value_991)
                        _stmt_stack[-1].append(value_992)
                        value_993 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_968, value_969, value_992)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_994 = local_t2p_l145_0cd52f4c23_452
                        value_995 = _Cell(value_994)
                        _stmt_stack[-1].append(value_995)
                        value_996 = _Cell("function")
                        _stmt_stack[-1].append(value_996)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_997 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_997)
                                local_t2p_l166_17780fbaaa_997 = value_997
                                _roots.scopes[-1].append(local_t2p_l166_17780fbaaa_997)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_999 = local_t2p_l166_17780fbaaa_997
                                value_1000 = _Cell(value_999)
                                _stmt_stack[-1].append(value_1000)
                                value_1001 = _Cell("name")
                                _stmt_stack[-1].append(value_1001)
                                value_1002 = "função"
                                value_1003 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1002,))
                                _stmt_stack[-1].append(value_1003)
                                value_1004 = _Cell(value_1003)
                                _stmt_stack[-1].append(value_1004)
                                value_1005 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1000, value_1001, value_1004)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_1006 = local_t2p_l166_17780fbaaa_997
                                value_1007 = _Cell(value_1006)
                                _stmt_stack[-1].append(value_1007)
                                value_1008 = _Cell("articles")
                                _stmt_stack[-1].append(value_1008)
                                value_1009 = local_t2p_l133_93c8fd8dd5_32
                                value_1010 = _Cell(value_1009)
                                _stmt_stack[-1].append(value_1010)
                                value_1011 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1010)
                                _stmt_stack[-1].append(value_1011)
                                value_1012 = _Cell(value_1011)
                                _stmt_stack[-1].append(value_1012)
                                value_1013 = _Cell("feminine")
                                _stmt_stack[-1].append(value_1013)
                                value_1014 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1012, value_1013)
                                _stmt_stack[-1].append(value_1014)
                                value_1015 = _Cell(value_1014)
                                _stmt_stack[-1].append(value_1015)
                                value_1016 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_1007, value_1008, value_1015)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_1017 = local_t2p_l166_17780fbaaa_997
                            value_1018 = value_1017
                        value_1019 = _Cell(value_1018)
                        _stmt_stack[-1].append(value_1019)
                        value_1020 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_995, value_996, value_1019)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_1021 = local_t2p_l145_0cd52f4c23_452
                    value_1022 = value_1021
                value_1023 = _Cell(value_1022)
                _stmt_stack[-1].append(value_1023)
                value_1024 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_451, value_1023)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_1025 = _Cell("")
                _stmt_stack[-1].append(value_1025)
                value_1026 = _Cell(1.0)
                _stmt_stack[-1].append(value_1026)
                value_1027 = _Cell("(issue) => {\n        switch (issue.code) {\n            case \"invalid_type\": {\n                const expected = translateOriginWithArticle(issue.expected, \"indefinite\");\n                const receivedType = util.parsedType(issue.input);\n                const received = translateOriginWithArticle(receivedType, \"indefinite\");\n                return `Entrada inválida: esperava ${expected}, recebeu ${received}`;\n            }\n            case \"invalid_value\":\n                if (issue.values.length === 1)\n                    return `Entrada inválida: esperava ${util.stringifyPrimitive(issue.values[0])}`;\n                return `Opção inválida: esperava uma das seguintes opções: ${util.joinValues(issue.values, \"|\")}`;\n            case \"too_big\": {\n                const adj = issue.inclusive ? \"<=\" : \"<\";\n                const sizing = getSizing(issue.origin);\n                if (sizing)\n                    return `Demasiado grande: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} tivesse ${adj} ${issue.maximum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                return `Demasiado grande: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} fosse ${adj} ${issue.maximum.toString()}`;\n            }\n            case \"too_small\": {\n                const adj = issue.inclusive ? \">=\" : \">\";\n                const sizing = getSizing(issue.origin);\n                if (sizing) {\n                    return `Demasiado pequeno: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} tivesse ${adj} ${issue.minimum.toString()} ${sizing.unit ?? \"elementos\"}`;\n                }\n                return `Demasiado pequeno: esperava que ${translateOriginWithArticle(issue.origin, \"definite\")} fosse ${adj} ${issue.minimum.toString()}`;\n            }\n            case \"invalid_format\": {\n                const _issue = issue;\n                if (_issue.format === \"starts_with\")\n                    return `Texto inválido: deve começar por \"${_issue.prefix}\"`;\n                if (_issue.format === \"ends_with\")\n                    return `Texto inválido: deve terminar em \"${_issue.suffix}\"`;\n                if (_issue.format === \"includes\")\n                    return `Texto inválido: deve incluir \"${_issue.includes}\"`;\n                if (_issue.format === \"regex\")\n                    return `Texto inválido: deve corresponder ao padrão ${_issue.pattern}`;\n                return `Formato d${FormatDictionary[_issue.format] ?? issue.format} inválido`;\n            }\n            case \"not_multiple_of\":\n                return `Número inválido: deve ser múltiplo de ${issue.divisor}`;\n            case \"unrecognized_keys\": {\n                const plural = issue.keys.length > 1 ? \"s\" : \"\";\n                return `Chave${plural} inválida${plural}: ${util.joinValues(issue.keys, \", \")}`;\n            }\n            case \"invalid_key\":\n                return `Entrada inválida n${translateOriginWithArticle(issue.origin, \"definite\")}`;\n            case \"invalid_union\":\n                if (issue.options && Array.isArray(issue.options) && issue.options.length > 0) {\n                    const opts = issue.options.map((o) => `'${o}'`).join(\" | \");\n                    return `Valor de discriminação inválido. Esperava ${opts}`;\n                }\n                return \"Entrada inválida\";\n            case \"invalid_element\":\n                return `Entrada inválida n${translateOriginWithArticle(issue.origin, \"definite\")}`;\n            default:\n                return `Entrada inválida`;\n        }\n    }")
                _stmt_stack[-1].append(value_1027)
                value_1028 = _Cell(False)
                _stmt_stack[-1].append(value_1028)
                value_1029 = _Cell(True)
                _stmt_stack[-1].append(value_1029)
                value_1030 = local_t2p_l129_56603719a4_6
                value_1031 = _Cell(value_1030)
                _stmt_stack[-1].append(value_1031)
                value_1032 = local_t2p_l132_5f21fb8a24_28
                value_1033 = _Cell(value_1032)
                _stmt_stack[-1].append(value_1033)
                value_1034 = local_t2p_l130_57da4bd172_15
                value_1035 = _Cell(value_1034)
                _stmt_stack[-1].append(value_1035)
                def value_1036(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_1037 = capture0.get()
                        value_1038 = _Cell(value_1037)
                        value_1039 = capture1.get()
                        value_1040 = _Cell(value_1039)
                        value_1041 = capture2.get()
                        value_1042 = _Cell(value_1041)
                        return value_1036(value_1038, value_1040, value_1042)
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3eccd20665), (state, capture0, capture1, capture2,))
                value_1043 = _roots.keep(value_1036(value_1031, value_1033, value_1035))
                value_1044 = _Cell(value_1043)
                _stmt_stack[-1].append(value_1044)
                value_1045 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1025, value_1026, value_1027, value_1028, value_1029, value_1044)
                _stmt_stack[-1].append(value_1045)
                _roots.operands[0].append(value_1045)
                return value_1045
            except (_Return, _Thrown) as _stmt_error:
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
                value_1046 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_1046)
                return value_1046
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_a91b0365f5(state, local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a91b0365f5"
    with state._heap.frame(state, (local_t2p_l167_539316a31d_0, local_t2p_l168_b0cb593167_1, local_t2p_l169_cfb1510321_2, local_t2p_l170_ee05324780_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l170_ee05324780_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l167_539316a31d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l168_b0cb593167_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = fn____npm_cache_packages_e149b34141797f1bdf_ac28803aa6(state, value_6, value_8, value_10)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0f103dc05d = False
def fn____npm_cache_packages_e149b34141797f1bdf_0f103dc05d(state, local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0f103dc05d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f103dc05d, unit_232313f05355, unit_3d0c4d3b503e, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f103dc05d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0f103dc05d = True
    with state._heap.frame(state, (local_t2p_l171_a234491217_0, local_t2p_l172_329f1406cf_1, local_t2p_l173_06567c6827_2, local_t2p_l174_40543aba3e_3,)) as _roots:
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
                        local_t2p_l175_9a4619eb6b_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l175_9a4619eb6b_5)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l175_9a4619eb6b_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell("localeError")
                        _stmt_stack[-1].append(value_9)
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_4c63edd4d9.get()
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
                                local_t2p_l176_e12fe5541c_17 = _roots.bind(_Cell(value_17))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_19 = _roots.keep(local_t2p_l176_e12fe5541c_17)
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
                    value_27 = local_t2p_l175_9a4619eb6b_5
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

def fn____npm_cache_packages_e149b34141797f1bdf_223bdca231(state, local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_223bdca231"
    with state._heap.frame(state, (local_t2p_l177_6943ff4e80_0, local_t2p_l178_3fae759af4_1, local_t2p_l179_3f91bb9e57_2, local_t2p_l180_1b5db7117d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l180_1b5db7117d_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l177_6943ff4e80_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l178_3fae759af4_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l179_3f91bb9e57_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = fn____npm_cache_packages_e149b34141797f1bdf_0f103dc05d(state, value_6, value_8, value_10, value_12)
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

def fn____npm_cache_packages_e149b34141797f1bdf_2b384ec969(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2b384ec969"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

def fn____npm_cache_packages_e149b34141797f1bdf_b1727c9948(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b1727c9948"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_18e9ccfc4e.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf60f450b = False
def fn____npm_cache_packages_e149b34141797f1bdf_0cf60f450b(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0cf60f450b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf60f450b, unit_5f1acd6a945c, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf60f450b:
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0cf60f450b = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(value_1)
                _stmt_stack[-1].append(value_2)
                def value_3():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a(state)
                    def clone():
                        return value_3()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e76a2a328a), (state, ))
                value_4 = _roots.keep(value_3())
                value_5 = _Cell(value_4)
                _stmt_stack[-1].append(value_5)
                def value_6():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb(state)
                    def clone():
                        return value_6()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_50e87163eb), (state, ))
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
                value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_9db2003d38.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                def value_12():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_82f054657e(state)
                    def clone():
                        return value_12()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_82f054657e, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_82f054657e), (state, ))
                value_13 = _roots.keep(value_12())
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                def value_15():
                    def invoke():
                        return fn____npm_cache_packages_e149b34141797f1bdf_01197823f1(state)
                    def clone():
                        return value_15()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_01197823f1, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_01197823f1), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6a1d35c309 = False
def fn____npm_cache_packages_e149b34141797f1bdf_6a1d35c309(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6a1d35c309"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a1d35c309, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a1d35c309:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6a1d35c309 = True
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_83d8dcf578 = False
def fn____npm_cache_packages_e149b34141797f1bdf_83d8dcf578(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_83d8dcf578"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_83d8dcf578, unit_4d89f1d7a209, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_83d8dcf578:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_83d8dcf578 = True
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
                        return fn____npm_cache_packages_e149b34141797f1bdf_223bdca231(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_223bdca231, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_223bdca231), (state, ))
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4f2ebc0ca9 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4f2ebc0ca9(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4f2ebc0ca9"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f2ebc0ca9, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f2ebc0ca9:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4f2ebc0ca9 = True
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

def fn____npm_cache_packages_e149b34141797f1bdf_29c5b591d6(state) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_29c5b591d6"
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = fn____npm_cache_packages_e149b34141797f1bdf_0cf60f450b(state)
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
