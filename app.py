import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def main():
    # Set page configuration
    st.set_page_config(
        page_title="Arithmetic Sequence Generator",
        page_icon="🔢",
        layout="centered"
    )
    
    # Main title
    st.title("🔢 Arithmetic Sequence Generator")
    st.markdown("Generate arithmetic sequences by specifying the first term, common difference, and number of terms.")
    
    # Create input section
    st.header("Input Parameters")
    
    # Input fields in columns for better layout
    col1, col2 = st.columns(2)
    
    with col1:
        first_term = st.number_input(
            "First Term (a₁)",
            value=1.0,
            step=1.0,
            help="The first term of the arithmetic sequence"
        )
        
        common_difference = st.number_input(
            "Common Difference (d)",
            value=1.0,
            step=1.0,
            help="The constant difference between consecutive terms"
        )
    
    with col2:
        num_terms = st.number_input(
            "Number of Terms (n)",
            min_value=1,
            max_value=1000,
            value=10,
            step=1,
            help="How many terms to generate (must be positive)"
        )
    
    # Add some spacing
    st.markdown("---")
    
    # Validation and sequence generation
    try:
        # Input validation
        if num_terms <= 0:
            st.error("❌ Number of terms must be a positive integer!")
            return
        
        if num_terms > 1000:
            st.error("❌ Number of terms cannot exceed 1000!")
            return
        
        # Generate the sequence
        sequence = generate_arithmetic_sequence(first_term, common_difference, num_terms)
        
        # Display sequence information
        st.header("Generated Arithmetic Sequence")
        
        # Show formula
        st.markdown(f"**Formula:** aₙ = {first_term} + (n - 1) × {common_difference}")
        
        # Display sequence statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("First Term", f"{sequence[0]:.2f}")
        with col2:
            st.metric("Last Term", f"{sequence[-1]:.2f}")
        with col3:
            st.metric("Sum of Terms", f"{sum(sequence):.2f}")
        
        # Display the sequence
        st.subheader("Sequence Terms")
        
        # Create a more readable display
        if num_terms <= 50:
            # For smaller sequences, show as numbered list
            sequence_text = ""
            for i, term in enumerate(sequence, 1):
                if term == int(term):  # If it's a whole number
                    sequence_text += f"{i}. a₍{i}₎ = {int(term)}\n"
                else:
                    sequence_text += f"{i}. a₍{i}₎ = {term:.2f}\n"
            
            st.text(sequence_text)
        else:
            # For larger sequences, show in a more compact format
            st.write("**First 10 terms:**")
            first_10 = [f"{term:.2f}" if term != int(term) else str(int(term)) for term in sequence[:10]]
            st.write(", ".join(first_10) + "...")
            
            if num_terms > 20:
                st.write("**Last 10 terms:**")
                last_10 = [f"{term:.2f}" if term != int(term) else str(int(term)) for term in sequence[-10:]]
                st.write("..., " + ", ".join(last_10))
        
        # Option to download the sequence
        if st.button("📥 Download Sequence as Text"):
            sequence_str = "\n".join([f"Term {i+1}: {term}" for i, term in enumerate(sequence)])
            st.download_button(
                label="Download",
                data=sequence_str,
                file_name=f"arithmetic_sequence_a1_{first_term}_d_{common_difference}_n_{num_terms}.txt",
                mime="text/plain"
            )
    
    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")
        st.info("Please check your input values and try again.")
    
    # Add information section
    with st.expander("ℹ️ About Arithmetic Sequences"):
        st.markdown("""
        An **arithmetic sequence** is a sequence of numbers where the difference between consecutive terms is constant.
        
        **Key Properties:**
        - **First term (a₁):** The starting value of the sequence
        - **Common difference (d):** The constant value added to each term to get the next term
        - **General term formula:** aₙ = a₁ + (n - 1) × d
        - **Sum formula:** Sₙ = n/2 × (2a₁ + (n - 1) × d)
        
        **Examples:**
        - 2, 5, 8, 11, 14... (a₁ = 2, d = 3)
        - 10, 7, 4, 1, -2... (a₁ = 10, d = -3)
        - 1, 1, 1, 1, 1... (a₁ = 1, d = 0)
        """)

if __name__ == "__main__":
    main()
