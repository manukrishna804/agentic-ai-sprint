import time


# ==========================================
# LATENCY MEASUREMENT
# ==========================================

def start_timer():
    return time.perf_counter()


def stop_timer(start_time):
    return time.perf_counter() - start_time


# ==========================================
# TOKEN EXTRACTION
# ==========================================

def extract_token_usage(response):

    usage = response.usage

    return {
        "input_tokens": usage.prompt_tokens,
        "output_tokens": usage.completion_tokens,
        "total_tokens": usage.total_tokens
    }


# ==========================================
# COST CALCULATION
# ==========================================

def calculate_cost(input_tokens, output_tokens,
                   input_price_per_million,
                   output_price_per_million):

    input_cost = (
        input_tokens * input_price_per_million
    ) / 1_000_000

    output_cost = (
        output_tokens * output_price_per_million
    ) / 1_000_000

    total_cost = input_cost + output_cost

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }
def calculate_cost(input_tokens, output_tokens,
                   input_price_per_million,
                   output_price_per_million):

    input_cost = (
        input_tokens * input_price_per_million
    ) / 1_000_000

    output_cost = (
        output_tokens * output_price_per_million
    ) / 1_000_000

    total_cost = input_cost + output_cost

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": total_cost
    }