from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional
from .utils import (
    is_palindrome, 
    count_unique_characters, 
    generate_sha256_hash, 
    count_words, 
    get_character_frequency
)
from .models import StringAnalysis

app = FastAPI(title="String Analyzer Service")

# In-memory storage (replace with database in production)
stored_strings = {}

@app.post("/strings", status_code=201, response_model=StringAnalysis)
def create_string_analysis(value: str):
    # Validate input
    if not isinstance(value, str):
        raise HTTPException(status_code=422, detail="Input must be a string")
    
    # Generate unique hash
    string_hash = generate_sha256_hash(value)
    
    # Check for existing string
    if string_hash in stored_strings:
        raise HTTPException(status_code=409, detail="String already exists")
    
    # Compute analysis
    analysis = StringAnalysis(
        id=string_hash,
        value=value,
        properties={
            "length": len(value),
            "is_palindrome": is_palindrome(value),
            "unique_characters": count_unique_characters(value),
            "word_count": count_words(value),
            "character_frequency_map": get_character_frequency(value)
        }
    )

    # Store the analysis
    stored_strings[string_hash] = analysis
    
    
@app.get("/strings/{string_value}", response_model=StringAnalysis)
def get_specific_string(string_value: str):
    """Retrieve a specific analyzed string"""
    string_hash = generate_sha256_hash(string_value)
    
    if string_hash not in stored_strings:
        raise HTTPException(status_code=404, detail="String not found")
    
    return stored_strings[string_hash]

@app.get("/strings", response_model=List[StringAnalysis])
def get_filtered_strings(
    is_palindrome: Optional[bool] = None,
    min_length: Optional[int] = None,
    max_length: Optional[int] = None,
    word_count: Optional[int] = None,
    contains_character: Optional[str] = None
):
    """Filter strings based on various criteria"""
    filtered_strings = []
    
    for string_analysis in stored_strings.values():
        props = string_analysis.properties
        
        # Apply filters
        if is_palindrome is not None and props['is_palindrome'] != is_palindrome:
            continue
        
        if min_length is not None and props['length'] < min_length:
            continue
        
        if max_length is not None and props['length'] > max_length:
            continue
        
        if word_count is not None and props['word_count'] != word_count:
            continue
        
        if contains_character is not None:
            if contains_character.lower() not in props['character_frequency_map']:
                continue
        
        filtered_strings.append(string_analysis)
    
    return filtered_strings

@app.get("/strings/filter-by-natural-language")
def natural_language_filter(query: str):
    """Advanced natural language filtering"""
    # Basic natural language parsing
    query_lower = query.lower()
    parsed_filters = {}
    
    # Example parsing rules
    if "palindrome" in query_lower:
        parsed_filters['is_palindrome'] = True
    
    if "single word" in query_lower:
        parsed_filters['word_count'] = 1
    
    if "longer than" in query_lower:
        # Extract number (very basic parsing)
        import re
        match = re.search(r'longer than (\d+)', query_lower)
        if match:
            parsed_filters['min_length'] = int(match.group(1)) + 1
    
    # Perform filtering based on parsed query
    filtered_results = get_filtered_strings(**parsed_filters)
    
    return {
        "data": filtered_results,
        "count": len(filtered_results),
        "interpreted_query": {
            "original": query,
            "parsed_filters": parsed_filters
        }
    }

@app.delete("/strings/{string_value}", status_code=204)
def delete_string(string_value: str):
    """Delete a specific string"""
    string_hash = generate_sha256_hash(string_value)
    
    if string_hash not in stored_strings:
        raise HTTPException(status_code=404, detail="String not found")
    
    del stored_strings[string_hash]
    return None
